# bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_588db2ce

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico basados en la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado a tareas seq2seq) y entrenados bajo parameterizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. Este checkpoint concreto, `bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_588db2ce`, tiene 157.384.704 parametros y esta especializado en generacion de moleculas representadas como cadenas SMILES, con el prefijo `gpe` en el identificador que sugiere un ajuste orientado a generacion guiada o condicionada.

El modelo resuelve el problema de generar estructuras moleculares validas y quimicamente plausibles a partir de texto o condiciones, una tarea clasica de drug discovery y quimica computacional donde los modelos de lenguaje sobre SMILES han demostrado ser competitivos frente a enfoques de grafos. Su relevancia practica radica en que se publica con licencia Apache 2.0, pesos en safetensors compatibles con `transformers`, y un mecanismo de escalado de logits especifico de muP que debe aplicarse obligatoriamente para muestrear correctamente.

Es un modelo pequeno (157M parametros) pensado para inferencia en GPU de consumo o incluso CPU, y forma parte de una coleccion mas amplia de checkpoints NovoMolGen del mismo autor con distintos tamanos y configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivado de Gemma) |
| Parametros totales | 157.384.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales relevantes: `d_model = 768`, `d_base = 384` (muP), `logit_mult = 384 / 768 = 0.5`. Tamano del repositorio: 6,3 GB. Creado el 2026-12-16, actualizado el 2026-12-16. Descargas y likes en el Hub: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, que combina un encoder y un decoder transformer con las mejoras de Gemma (RMSNorm, atencion con RoPE, activaciones GeGLU) adaptadas al paradigma text2text. La tarea es text2text-generation aplicada a quimica: entrada en texto (posiblemente con prefijos o condiciones) y salida en forma de cadena SMILES.

El entrenamiento se realiza bajo parameterizacion muP con anchura base `d_base = 384`. Esto implica que la escala de los logits debe multiplicarse por `384 / d_model` en tiempo de inferencia; para este checkpoint, con `d_model = 768`, el multiplicador es 0,5. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. La forma recomendada de carga es mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de logits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `gpe` del identificador no se explica en la model card.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto o condiciones (text2text-generation).
- Modelado de lenguaje quimico de dominio especifico entrenado sobre representaciones SMILES.
- Compatibilidad con el ecosistema `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Carga mediante utilidades propias del proyecto NovoMolGen (`load_novomolgen`, `download_revision`) que gestionan el escalado muP.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte multilingue; el dominio es quimico y la salida es SMILES (lenguaje independiente del idioma natural).

## Casos de uso

- Generacion de librerias virtuales de moleculas: el modelo puede muestrear grandes conjuntos de SMILES validos para cribado virtual en pipelines de drug discovery, aprovechando su bajo coste computacional (157M parametros) para generar miles de candidatos por hora en una sola GPU.
- Filtrado y priorizacion de candidatos: combinado con un filtro de validez quimica (RDKit) y predictores de propiedades (ADMET, docking), el modelo actua como generador de propuestas dentro de un bucle de optimizacion.
- Exploracion condicionada por prefijos: el sufijo `gpe` y la naturaleza text2text permiten condicionar la generacion con texto (por ejemplo, scaffolds o restricciones), util para diseno de analogos alrededor de una estructura lider.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de propiedades quimicas o de retrosintesis.
- Prototipado rapido en investigacion: al ser un checkpoint pequeno con licencia Apache 2.0, es adecuado para experimentos academicos de generacion molecular sin necesidad de infraestructura de gran escala.
- Integracion en servicios de quimica computacional: el modelo puede servirse detras de una API compatible con `transformers` o con endpoints gestionados, y usarse como componente de generacion en herramientas internas de diseno molecular.
- Comparacion de configuraciones muP: al formar parte de una coleccion de checkpoints NovoMolGen con distintos tamanos y configuraciones, sirve para estudiar el efecto de la anchura y de muP en la calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,63 GB solo de pesos (157M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 0,31 GB de pesos; cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque estara infrautilizada.
- Cabe en GPU consumer y en CPU: si, es un modelo de 157M parametros; la inferencia en CPU es viable para generacion secuencial.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` indica compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de lenguaje quimico sobre SMILES de tamano pequeno (menos de 200M parametros), donde existen alternativas como ChemGPT o MolT5, pero no se dispone de datos verificados para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_gpe_588db2ce | 157.384.704 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model = 0.5` produce logits con temperatura efectiva incorrecta. Es imprescindible usar `load_novomolgen`.
- **Validez quimica no garantizada**: como todo modelo generativo sobre SMILES, puede producir cadenas sintacticamente invalidas o quimicamente implausibles; se recomienda validar con RDKit antes de cualquier uso en produccion.
- **Riesgo de alucinacion**: el modelo puede generar moleculas que no corresponden a compuestos reales o con propiedades no verificadas; no debe usarse como fuente de verdad quimica sin validacion experimental o computacional.
- **Sesgos del dataset**: no se documenta la composicion del dataset de entrenamiento, por lo que se desconocen sesgos hacia ciertas clases de compuestos o scaffolds.
- **Idiomas y contexto**: no se documenta la longitud de contexto ni el soporte de idiomas; el modelo es de dominio quimico y no debe esperarse capacidad conversacional general.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y de los datos de entrenamiento (no documentados) antes de desplegar en produccion.
- **Madurez**: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta y fue creado en 2026-12-16; no hay evidencia publica de uso en produccion.
- **Documentacion incompleta**: la model card no detalla datos de entrenamiento, benchmarks, contexto ni cuantizaciones; la evaluacion independiente es necesaria antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_588db2ce
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
