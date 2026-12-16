# bisectgroup/NovoMolGen_qwen3_32m_safe_gpe_a0e4da37

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, construidos sobre la arquitectura Qwen3 y orientados a la generacion de moleculas representadas como cadenas de texto. Este checkpoint concreto, `NovoMolGen_qwen3_32m_safe_gpe_a0e4da37`, tiene 32.260.992 parametros y un ancho de modelo (`d_model`) de 384, lo que lo situa en la categoria de modelos pequenos aptos para inferencia en CPU o GPU de consumo.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una decision de diseno que permite transferir hiperparametros entre distintos tamanos de la familia sin reajustar la temperatura efectiva de los logits. Para este checkpoint concreto el multiplicador de readout es `384 / 384 = 1`, por lo que no requiere correccion adicional, pero la model card advierte de que el modelo debe cargarse mediante el helper `load_novomolgen` para garantizar la aplicacion correcta del escalado muP en caso de reutilizar el codigo con otros anchos.

Su relevancia radica en que cubre un nicho especifico, la generacion molecular con modelos de lenguaje pequenos y licencia Apache 2.0, con etiquetas que indican entrenamiento orientado a quimica y generacion molecular. El sufijo `safe_gpe` sugiere un ajuste o filtrado de seguridad sobre el checkpoint base, aunque la model card no detalla el procedimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, representacion molecular textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (`d_model`) | 384 |
| Parametrizacion | muP con `d_base = 384`, `logit_mult = 1` |
| Tamano del repositorio | 1.0 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer causal de la familia Qwen3, con 32,26 millones de parametros y `d_model = 384`. El entrenamiento se realiza bajo maximal-update parameterization (muP), una parametrizacion que escala las inicializaciones, tasas de aprendizaje y readout de logits en funcion del ancho del modelo, de modo que los hiperparametros optimos a un ancho base (`d_base = 384`) son transferibles a otros anchos de la misma familia. En concreto, los logits se calculan como `raw_logits * (384.0 / d_model)`; para este checkpoint el factor es 1 y no hay distorsion de temperatura efectiva.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El sufijo `safe_gpe` y las etiquetas `chemistry` y `molecular-generation` indican que el modelo esta especializado en representaciones textuales de moleculas (probablemente SMILES u otra notacion lineal), pero no se especifica el corpus ni el esquema de seguridad aplicado. No se mencionan innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto especializada en notacion molecular y quimica.
- Generacion de moleculas validas en formato textual (SMILES u equivalente, segun el tokenizador del proyecto).
- Modelado de lenguaje condicionado por prefijo, util para generacion guiada y filtrado por propiedades.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni de vision, audio o thinking mode.
- Carga mediante el helper `load_novomolgen`, que instala el hook de escalado muP del readout.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas moleculares condicionadas por un prefijo para producir bibliotecas de candidatos que despues se filtran con docking o modelos de propiedad.
- Filtrado de seguridad quimica: el sufijo `safe_gpe` sugiere un ajuste orientado a reducir la generacion de estructuras problematicas, util en pipelines de generacion con requisitos de cumplimiento.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para entrenar o validar modelos de QSAR/QSPR en regimenes con pocos datos experimentales.
- Prototipado rapido en entornos de investigacion: con 32 millones de parametros, el modelo puede ejecutarse en una unica GPU de consumo o incluso en CPU para experimentos exploratorios de generacion molecular.
- Generacion condicionada en pipelines de optimizacion: integrar el modelo como generador de propuestas dentro de bucles de optimizacion multiobjetivo (farmacocinetica, toxicidad, sintetizabilidad).
- Fine-tuning especifico de dominio: al estar bajo licencia Apache 2.0 y con parametrizacion muP, es una base adecuada para ajustar sobre conjuntos propietarios de moleculas manteniendo hiperparametros transferibles.
- Demostraciones y docencia: su tamano reducido permite desplegarlo en notebooks o entornos de aula para ilustrar generacion molecular con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 130 MB de pesos, mas activaciones y cache KV; en la practica cabe en cualquier GPU con 1 GB o mas.
- VRAM estimada en fp16/bf16: alrededor de 65 MB de pesos, con overhead de runtime inferior a 500 MB en la mayoria de configuraciones.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, A100, H100 o incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo sin problemas, incluidas GPUs integradas con al menos 1-2 GB de memoria disponible.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), `text-generation-inference` (segun tags), endpoints compatibles del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM, aunque al ser un transformer Qwen3 estandar podria convertirse a GGUF con herramientas externas, con la advertencia de preservar el escalado muP del readout.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (32M) se espera inferencia en milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el checkpoint comparte familia (Qwen3) con modelos mucho mayores de la misma arquitectura, pero no hay numeros que permitan comparar rendimiento. Alternativas tipicas en generacion molecular con modelos de lenguaje (como ChemGPT, MolGPT o modelos basados en GPT-2 pequenos) no aparecen en la informacion disponible, por lo que no se incluye tabla comparativa con cifras.

## Limitaciones y advertencias

- La model card advierte explicitamente de que no se debe muestrear con `AutoModelForCausalLM` en crudo sin aplicar el multiplicador muP del readout; en anchos distintos de 384 la temperatura efectiva seria incorrecta. Para este checkpoint el multiplicador es 1, pero conviene usar `load_novomolgen` para mantener consistencia con el resto de la familia.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir cadenas moleculares sintacticamente invalidas o quimicamente inverosimiles; se recomienda validacion con RDKit u otra herramienta antes de usar las salidas.
- No se documenta la longitud de contexto, lo que limita el diseno de prompts largos o generaciones condicionadas por historiales extensos.
- No se documenta el procedimiento de "safe" del sufijo `safe_gpe`, por lo que no debe asumirse que el modelo garantiza la ausencia de moleculas peligrosas o restringidas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni asume responsabilidad por el uso de las moleculas generadas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria; conviene evaluarlo internamente antes de llevarlo a produccion.
- No se documentan idiomas soportados; el modelo esta orientado a notacion molecular, no a texto natural multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_gpe_a0e4da37
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este checkpoint.
