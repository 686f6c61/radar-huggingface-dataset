# Afrophoenix1952/Red

## Resumen

Red es un adaptador LoRA publicado por el usuario Afrophoenix1952 sobre el modelo base `unsloth/Qwen4-35B-A3B`. Se distribuye como un repositorio de PEFT (version 0.22.0) con pesos en safetensors y una conversion a GGUF, entrenado mediante las tecnicas SFT y DPO segun las etiquetas del autor. El modelo esta pensado para generacion de texto conversacional y hereda la arquitectura del modelo base, aunque la model card no aporta detalles propios sobre arquitectura, datos de entrenamiento ni evaluacion.

El dato mas concreto disponible es el recuento de parametros del checkpoint safetensors: 56.376.690.560 parametros totales, un tamano que no coincide con el sufijo "35B-A3B" del nombre del modelo base, lo que sugiere que el recuento incluye pesos fusionados o componentes adicionales del adaptador. El repositorio ocupa 215,7 GB, un tamano considerable para un adaptador, coherente con la presencia de pesos en precision completa o multiples variantes de cuantizacion.

La relevancia de esta ficha es limitada: el modelo no tiene descargas ni likes, la licencia y los idiomas no estan declarados, y la model card es una plantilla sin rellenar. Cualquier evaluacion en produccion deberia partir de una verificacion directa del comportamiento del modelo, no de la documentacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `unsloth/Qwen4-35B-A3B`; el sufijo A3B sugiere arquitectura MoE con 3B parametros activos, sin confirmar) |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre del modelo base indica "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo); niveles concretos no disponibles; etiqueta `imatrix` presente |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |
| Modelo base | `unsloth/Qwen4-35B-A3B` |
| Libreria | PEFT 0.22.0 |
| Tecnicas de entrenamiento | SFT y DPO (segun tags) |
| Tamano del repositorio | 215,7 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. El adaptador se construye sobre `unsloth/Qwen4-35B-A3B`, un modelo base cuyo nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque este dato no esta confirmado en la documentacion proporcionada. El adaptador se distribuye como LoRA mediante PEFT, lo que implica que se aplica sobre los pesos del modelo base y requiere cargar ambos para la inferencia.

El entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization), segun las etiquetas del repositorio. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros, el regimen de precision ni si hubo etapas adicionales de RLHF. La model card incluye una referencia generica al calculo de emisiones de carbono (Lacoste et al., 2019) sin rellenar los campos correspondientes. No se documenta ninguna innovacion tecnica propia del adaptador.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Ajuste fino supervisado (SFT) y alineacion por preferencias (DPO), lo que en principio deberia mejorar la calidad y el seguimiento de instrucciones respecto al modelo base, aunque no hay evaluacion que lo respalde.
- Capacidades heredadas del modelo base: no documentadas en la informacion disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador puede cargarse sobre el modelo base con PEFT y usarse para experimentar con respuestas afinadas por DPO, aunque la falta de evaluacion obliga a validar la calidad antes de cualquier uso real.
- Investigacion sobre alineacion: al combinar SFT y DPO, el checkpoint sirve como material de estudio para comparar el efecto del ajuste por preferencias frente al modelo base en tareas controladas.
- Despliegue local con llama.cpp u Ollama: la presencia de pesos GGUF en el repositorio permite probar el modelo en entornos sin GPUs de datacenter, siempre que se verifique la integridad de la conversion.
- Experimentos de cuantizacion: la etiqueta `imatrix` sugiere que se generaron matrices de importancia para cuantizacion, lo que facilita estudiar la degradacion de calidad en distintos niveles GGUF.
- Fine-tuning adicional sobre dominio especifico: al ser un adaptador LoRA, puede combinarse o reentrenarse con PEFT para tareas concretas sin tocar los pesos completos del modelo base.
- Evaluacion comparativa de adaptadores comunitarios: util como caso de estudio de adaptadores publicados sin documentacion, para medir riesgos de reproducibilidad en la practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia orientativa, un modelo de ~35.000 millones de parametros en FP16 requiere del orden de 70 GB de VRAM; en cuantizacion de 4 bits, del orden de 20-25 GB. Estas cifras son estimaciones generales y no estan confirmadas para este checkpoint concreto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar A100 80 GB, H100 80 GB o configuraciones multi-GPU para precision completa.
- Compatibilidad con GPU de consumo: probable solo en cuantizaciones agresivas (GGUF Q4 o inferiores) y con modelos de ~35B; no confirmado. Una RTX 4090 de 24 GB podria ser insuficiente en FP16.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM o TGI requeririan conversion y verificacion del adaptador PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Red (este modelo) | 56.376.690.560 (safetensors) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador LoRA sobre Qwen4-35B-A3B |
| Modelo base `unsloth/Qwen4-35B-A3B` | ~35B (segun nombre) | no disponible | no disponible | Hugging Face | Referencia directa del adaptador |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables para comparar |

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Idiomas no declarados: el rendimiento en castellano es desconocido.
- Riesgo de alucinacion: no evaluado; al ser un adaptador afinado por DPO sin benchmarks, no hay evidencia de mitigacion.
- Recuento de parametros inconsistente con el nombre del modelo base (56,4B frente a "35B"): conviene verificar que los pesos del repositorio corresponden realmente al adaptador y no a una fusion.
- Repositorio de 215,7 GB: la descarga y el almacenamiento requieren planificacion; parte del volumen puede corresponder a duplicados o conversiones.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion por terceros.
- Etiquetas `imatrix` y GGUF sin documentacion: la calidad de las cuantizaciones no esta verificada.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Afrophoenix1952/Red
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Calculadora de impacto climatico (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de referencia citado en la model card: https://arxiv.org/abs/1910.09700
