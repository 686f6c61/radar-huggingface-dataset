# EuroVis2027-1181/Llama-3.2-11B-Vision-SciVisCap

## Resumen

Llama-3.2-11B-Vision-SciVisCap es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo multimodal meta-llama/Llama-3.2-11B-Vision-Instruct de Meta. Lo desarrolla el usuario EuroVis2027-1181 y esta especializado en la generacion de pies de figura (captioning) para visualizaciones cientificas, un dominio tecnico donde los modelos generalistas suelen producir descripciones genericas o imprecisas. El adaptador se entrena sobre el dataset SciVisCap, tambien publicado por el mismo autor.

El modelo hereda la arquitectura transformer multimodal de Llama 3.2 Vision (11B parametros, con codificador visual y decodificador de lenguaje) y anade un adaptador de bajo rango con rango 8 y alpha 32, entrenado durante 3 epocas con una longitud maxima de secuencia de 8.192 tokens mediante la libreria Unsloth. El repositorio solo contiene los pesos del adaptador (0,1 GB), no el modelo base completo, que es de acceso restringido (gated) y debe solicitarse por separado en Hugging Face.

Su relevancia es acotada pero clara: ofrece una via de bajo coste computacional para obtener descripciones especializadas de figuras cientificas (graficos, mapas de calor, diagramas de volumen, etc.) sin reentrenar el modelo base. Al ser un adaptador LoRA, se puede cargar sobre el modelo original con la libreria PEFT y combinarse con el resto de capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Llama 3.2 Vision) + adaptador LoRA |
| Parametros totales | 11B (modelo base); el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Llama 3.2 Vision) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.2-11B-Vision-Instruct, un transformer multimodal que combina un codificador de imagen con el decodificador de lenguaje de la familia Llama 3.2. El adaptador LoRA tiene rango 8 y alpha 32, y se entrena durante 3 epocas (checkpoint final) con tamano de lote 8, tasa de aprendizaje 1e-4 con schedule coseno y warmup del 10 %, longitud maxima de secuencia de 8.192 tokens y mediante Unsloth.

El entrenamiento se realiza sobre el dataset SciVisCap, orientado a pies de figura de visualizacion cientifica. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales sobre el adaptador. La innovacion principal es el propio ajuste de bajo rango sobre un modelo multimodal de 11B, que permite especializar el captioning sin reentrenar el modelo completo.

## Capacidades

- Generacion de texto e image-text-to-text: describe y captiona imagenes, en particular figuras de visualizacion cientifica.
- Capacidades multimodales heredadas del modelo base Llama 3.2 Vision (comprension de imagen y texto).
- Conversacional: pipeline declarado como conversacional e image-text-to-text.
- Especializacion en captioning de SciVis: el adaptador esta entrenado para producir pies de figura tecnicos en ese dominio.
- Soporte de tool calling y function calling: no documentado en la informacion disponible (el modelo base lo soporta, pero la model card no lo confirma para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): vision heredada del modelo base; audio y thinking mode no documentados.

## Casos de uso

- Generacion automatica de pies de figura en publicaciones cientificas: el adaptador describe graficos, mapas de calor y diagramas de volumen con vocabulario propio de SciVis, reduciendo el trabajo manual de documentacion de figuras.
- Indexacion y busqueda de figuras en repositorios de articulos: al generar captions normalizados, se pueden indexar figuras de papers y facilitar la busqueda semantica sobre ellas.
- Asistencia a la revision de articulos: genera descripciones de las figuras para comprobar si el pie original coincide con el contenido visual.
- Enriquecimiento de datasets de visualizacion cientifica: produce captions de forma masiva sobre lotes de figuras para construir corpus anotados.
- Accesibilidad: generar descripciones textuales de figuras para lectores con discapacidad visual en articulos y materiales docentes.
- Documentacion de paneles y dashboards cientificos: describir automaticamente visualizaciones generadas por herramientas de analisis para incluirlas en informes.
- Prototipado de bajo coste: al ser un adaptador LoRA de 0,1 GB, se puede cargar sobre el modelo base en entornos con recursos limitados para experimentar con captioning especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base Llama 3.2 Vision de 11B; el adaptador LoRA anade una sobrecarga minima (0,1 GB en disco). En precision completa (bf16) el modelo base requiere del orden de 22 GB solo para pesos, mas memoria para el codificador visual y el contexto; en cuantizacion de 4 bits se reduce aproximadamente a 6-8 GB, aunque no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: para bf16, GPU con 40-80 GB (A100, H100) o varias GPU consumer; para cuantizacion 4/8 bits, GPU consumer de gama alta como RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU consumer: si, en configuraciones cuantizadas (4 bits) en GPU con 16-24 GB, segun la implementacion; no confirmado por el autor.
- Opciones de despliegue: carga del adaptador con PEFT sobre el modelo base; el modelo base es compatible con vLLM, TGI y llama.cpp/Ollama en sus variantes cuantizadas, aunque la model card no detalla configuraciones de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-11B-Vision-SciVisCap (este) | 11B + LoRA | 8.192 tokens (entrenamiento) | Captioning de SciVis | llama3.2 | Adaptador publico, base gated |
| meta-llama/Llama-3.2-11B-Vision-Instruct | 11B | no disponible en esta ficha | Vision generalista | llama3.2 | Publico (gated) |
| Otros adaptadores LoRA de captioning cientifico | no disponible | no disponible | Captioning cientifico | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar meta-llama/Llama-3.2-11B-Vision-Instruct, que es de acceso restringido y exige solicitar permiso en su pagina de Hugging Face.
- La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni evaluaciones, por lo que el rendimiento real en SciVis no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision: puede describir elementos inexistentes en la figura o interpretar mal graficos atipicos.
- Sesgos: no documentados; hereda los sesgos del modelo base, no evaluados para este adaptador.
- Idiomas soportados no declarados; el entrenamiento parece orientado a un unico idioma (no confirmado).
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial y redistribucion; debe revisarse antes de produccion.
- Uso en produccion: sin benchmarks ni validacion publica, no se recomienda desplegarlo sin una evaluacion propia en el dominio objetivo.
- Fecha de creacion del repositorio (2026) y ausencia de descargas o likes: no hay evidencia de uso o validacion por la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EuroVis2027-1181/Llama-3.2-11B-Vision-SciVisCap
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct
- Dataset SciVisCap: https://huggingface.co/datasets/EuroVis2027-1181/SciVisCap
- Unsloth: https://github.com/unslothai/unsloth
