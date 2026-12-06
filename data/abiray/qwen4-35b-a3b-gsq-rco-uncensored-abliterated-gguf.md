# Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF

## Resumen

Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen4-35B-A3B, la variante de tipo mezcla de expertos (MoE) de la familia Qwen4 con capacidades de vision-lenguaje (pipeline image-text-to-text). El autor, Abiray, parte de dos linajes: la cuantizacion GSQ-RCO publicada por ISTA-DASLab y la version "uncensored" de OpenUncensored, sobre la que aplica un proceso de abliteration y re-cuantiza con matrices de importancia (imatrix).

El modelo resuelve el problema de desplegar localmente un modelo multimodal MoE de gran tamano en hardware de consumo, ofreciendo pesos GGUF listos para llama.cpp y derivados. Es relevante ahora porque combina tres tendencias: la popularizacion de arquitecturas MoE eficientes en inferencia, el interes por modelos sin filtros de rechazo para investigacion, y la disponibilidad de cuantizaciones de alta calidad para vision-lenguaje.

La informacion publicada es muy escasa: la model card solo contiene metadatos YAML, sin descripcion tecnica, sin datos de entrenamiento y sin benchmarks. Los datos de parametros (20.480.458.752) provienen del campo safetensors, aunque el nombre del modelo sugiere 35B totales con 3B activos, lo que genera una discrepancia que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capacidad vision-lenguaje (segun tags y nombre; no detallada en la model card) |
| Parametros totales | 20.480.458.752 (campo safetensors); el nombre indica 35B, dato no confirmado |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix y esquema GSQ-RCO (variantes concretas no listadas en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 97,1 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna. Por el nombre y los tags se infiere una arquitectura MoE (mezcla de expertos) con aproximadamente 3B parametros activos por token, heredada de Qwen4-35B-A3B, e integracion de vision para tareas image-text-to-text. El pipeline declarado (image-text-to-text) confirma el soporte multimodal, pero no se especifican el codificador visual, la resolucion de imagenes admitida ni el mecanismo de fusion de modalidades.

El entrenamiento original corresponde a Qwen (no documentado aqui). Sobre esa base, OpenUncensored aplico un proceso de "uncensoring" y Abiray una abliteration adicional, una tecnica que modifica direcciones de activacion para reducir los rechazos del modelo. La cuantizacion GSQ-RCO con imatrix proviene de ISTA-DASLab y busca preservar la calidad bajo compresion. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas especificas de esta version.

## Capacidades

- Generacion de texto y razonamiento general, heredados de la base Qwen4.
- Procesamiento de imagenes y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Codigo y matematicas: capacidades propias de la familia Qwen, aunque no verificadas en esta ficha.
- Multilingue: presumiblemente heredado de Qwen, pero no declarado en la model card.
- Comportamiento "uncensored"/abliterated: menor tendencia a rechazar peticiones, orientado a investigacion.
- Tool calling y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con la base original en tareas sensibles, en un entorno controlado.
- Despliegue local de un modelo multimodal: al estar en GGUF, se puede ejecutar en estaciones de trabajo con llama.cpp para prototipos de vision-lenguaje sin depender de la nube.
- Analisis de imagenes en entornos aislados: clasificacion y descripcion de imagenes en escenarios con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Generacion de descripciones y alt-text: produccion de texto alternativo para catalogos de imagenes, con la ventaja de un modelo MoE de bajo coste por token activo.
- Experimentacion con cuantizaciones: evaluacion comparativa de la calidad GSQ-RCO con imatrix frente a otras cuantizaciones del mismo modelo base.
- Educacion e investigacion academica: estudio del comportamiento de modelos MoE multimodales sin filtros para analisis de sesgos y robustez.
- Chat multimodal de proposito general: asistente conversacional que acepta imagenes y texto, adecuado para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo completo ocupa 97,1 GB, por lo que las variantes de mayor cuantizacion requeriran decenas de GB. Una cuantizacion Q4 de un modelo de ~20B rondaria los 12-14 GB, pero no se confirma el tamano real.
- GPU recomendadas: no confirmadas. Para un MoE de 3B activos, GPUs consumer de gama alta (RTX 4090, 24 GB) podrian bastar en cuantizaciones bajas; A100/H100 para variantes de mayor precision.
- Cabe en GPU consumer: probablemente en cuantizaciones Q4 o inferiores, aunque no hay datos oficiales.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio); compatibilidad con vLLM o TGI no confirmada para GGUF multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF | 20,48B (safetensors) / 35B-A3B (nombre) | no disponible | apache-2.0 | GGUF | Abliterated, multimodal, cuantizado |
| Qwen/Qwen4-35B-A3B | 35B-A3B (segun nombre) | no disponible | no disponible | safetensors | Base original, con filtros |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B (segun nombre) | no disponible | no disponible | no disponible | Version sin censura previa a la abliteration |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B-A3B (segun nombre) | no disponible | no disponible | GGUF | Cuantizacion GSQ-RCO sin abliteration |

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento; la evaluacion tecnica es incompleta.
- Discrepancia entre el nombre (35B) y los parametros del campo safetensors (20,48B); verificar antes de planificar hardware.
- La abliteration puede degradar capacidades generales y aumentar respuestas inapropiadas o inseguras; no recomendado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado.
- Al ser una cuantizacion GGUF, puede haber perdida de calidad frente a los pesos originales, especialmente en variantes de baja precision.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones de los modelos base encadenados (Qwen, OpenUncensored, ISTA-DASLab) antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta; sin validacion de la comunidad.
- Soporte multimodal en llama.cpp puede ser limitado o requerir versiones especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Version uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
