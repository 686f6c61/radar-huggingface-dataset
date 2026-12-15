# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_172a5bde

## Resumen

NovoMolGen es una familia de modelos de lenguaje químicos preentrenados orientados a la generación de moléculas, desarrollada por bisectgroup. Este checkpoint concreto, `NovoMolGen_qwen3_157m_smiles_atomwise_172a5bde`, emplea la arquitectura Qwen3 con 158.240.256 parámetros y un ancho de modelo (`d_model`) de 768, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que implica que los logits deben escalarse por el factor `logit_mult = 384 / d_model = 0.5` antes de muestrear. Esta es una característica técnica crítica: cargar el checkpoint con `AutoModelForCausalLM` sin aplicar el multiplicador produce temperaturas efectivas incorrectas. Por ello, el autor recomienda usar la función `load_novomolgen`, que instala automáticamente el hook de escalado del readout.

La relevancia del modelo radica en su especialización en química computacional (generación de cadenas SMILES con tokenización atomwise) dentro de un ecosistema de checkpoints escalables bajo muP, lo que facilita el escalado de hiperparámetros entre distintos tamaños de modelo sin reajustar la tasa de aprendizaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, familia Qwen3) |
| Parámetros totales | 158.240.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (`d_model`) | 768 |
| Multiplicador muP readout | 0.5 (`384 / 768`) |
| Librería | transformers |
| Tamaño del repositorio | 7.0 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de la familia Qwen3, con 158.240.256 parámetros y `d_model = 768`. El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una técnica que permite transferir hiperparámetros (tasa de aprendizaje, inicialización, escalado de logits) entre modelos de distintos anchos. En concreto, la salida del modelo debe multiplicarse por `384 / d_model` antes de aplicar softmax, de modo que para este checkpoint el factor es 0.5.

El dominio de entrenamiento es químico: el modelo genera representaciones moleculares en formato SMILES con tokenización atomwise (los tokens corresponden a átomos y no a fragmentos arbitrarios). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto especializada en química: produce cadenas SMILES válidas para representar moléculas.
- Tokenización atomwise: los tokens se corresponden con átomos, lo que facilita el control de validez química y la interpretabilidad de la generación.
- Generación condicionada y no condicionada de moléculas (según el uso típico de modelos de lenguaje químicos; no se detalla en la model card).
- Compatible con el ecosistema transformers (`text-generation`) y con text-generation-inference y endpoints compatibles.
- Soporte de escalado muP entre checkpoints de distintos anchos mediante `load_novomolgen`.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Diseño de fármacos asistido por IA: el modelo genera moléculas candidatas en formato SMILES que luego se filtran con modelos de docking o predictores de propiedades (ADMET). Su tokenización atomwise permite auditar la validez química de cada token generado.
- Generación de librerías combinatorias para cribado virtual: se muestrean cientos o miles de SMILES condicionados a fragmentos o scaffolds para alimentar pipelines de cribado virtual en descubrimiento temprano.
- Aumento de datos para modelos predictivos de propiedades: las moléculas generadas se usan para ampliar datasets de entrenamiento de modelos de regresión de solubilidad, toxicidad o permeabilidad.
- Exploración de espacio químico en investigación de materiales: generación de estructuras candidatas para polímeros, disolventes o electrocatalizadores, filtradas posteriormente con simulaciones DFT.
- Integración en pipelines de CI/CD de química computacional: al cargarse con `load_novomolgen` y exponerse como endpoint compatible con text-generation-inference, puede desplegarse como servicio interno para validar propuestas moleculares.
- Generación condicionada en bucles de optimización: combinado con un oráculo de propiedades, el modelo actúa como generador en un bucle de optimización iterativa de moléculas (por ejemplo, maximizar una puntuación de docking).
- Educación e investigación en química computacional: generación de ejemplos SMILES para docencia o para estudiar distribuciones de moléculas generadas por modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158 millones de parámetros, en fp16 el peso ocupa aproximadamente 0,32 GB; en fp32, unos 0,63 GB. Sumando caché KV y overhead, el modelo cabe holgadamente en cualquier GPU con 4 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference y endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.
- Nota: el tamaño del repositorio (7.0 GB) es mucho mayor que el peso del modelo, lo que sugiere que el repositorio contiene artefactos adicionales (checkpoints intermedios, tokenizador, código) no descritos en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158,2 M | no disponible | Química (SMILES atomwise) | Apache 2.0 | Hugging Face |
| Modelos de lenguaje químicos comparables | no disponible | no disponible | Química | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Riesgo de escalado incorrecto: si se carga el modelo con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5`, la temperatura efectiva será incorrecta y la calidad de las muestras se degradará. Es obligatorio usar `load_novomolgen`.
- Riesgo de alucinación química: como todo modelo de lenguaje, puede generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con RDKit u otras herramientas antes de usar las moléculas en pipelines reales.
- Sesgos del dataset de entrenamiento: no se documenta la composición del corpus, por lo que se desconocen sesgos hacia ciertas clases de moléculas.
- Limitaciones de idioma: el modelo está orientado a SMILES, no a texto natural; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan términos adicionales del autor.
- Caveat de producción: no se han publicado benchmarks ni métricas de validez química; antes de producción conviene evaluar la tasa de SMILES válidos y la diversidad de las muestras generadas.
- Documentación escasa: la model card no detalla longitud de contexto, dataset de entrenamiento ni procedimiento de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_172a5bde
