# femboysmasher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-GGUF es una cuantizacion estatica en formato GGUF del modelo MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, un derivado de la familia Qwen3.5 de 4B parametros al que se le han aplicado tecnicas de "abliteration" o "decensoring" (etiquetadas como heretic, uncensored y abliterated). El repositorio lo publica el usuario femboysmasher y las cuantizaciones las genera mradermacher, un prolifico creador de quants de la comunidad. El modelo base parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parametros, y este derivado elimina (o reduce) los mecanismos de rechazo y alineacion del modelo original.

La relevancia de esta ficha es acotada: se trata de un artefacto de la comunidad, sin model card tecnica propia, sin benchmarks publicados y con cero descargas en el momento de la consulta. No es un modelo para evaluacion academica ni para produccion empresarial, sino una variante de conveniencia para usuarios que necesitan un modelo pequeno, ejecutable en hardware de consumo y sin filtros de contenido, empaquetado en multiples niveles de cuantizacion GGUF.

El repo ocupa 39,7 GB porque incluye la totalidad de los quants (desde Q2_K hasta f16, mas los suplementos multimodales mmproj), aunque cada archivo individual pesa entre 1,9 GB y 8,5 GB. La licencia declarada es Apache 2.0, heredada del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplementos multimodales) |
| Idiomas soportados | Ingles (declarado) |
| Licencia | Apache 2.0 (heredada de Qwen3.5-4B) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer denso de la familia Qwen3.5. Sobre el se ha aplicado un proceso de abliteration (eliminacion de direcciones de activacion asociadas al rechazo) para producir la variante "SOMPOA-heresy-v2". No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3.5-4B en esta ficha, ni sobre el procedimiento exacto de abliteration aplicado por MuXodious, ni sobre si hubo fases de RLHF/DPO adicionales tras el decensoring.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el empaquetado: cuantizaciones estaticas generadas con llama.cpp a partir del modelo en precision completa, incluyendo suplementos mmproj que sugieren capacidad multimodal (vision) en el modelo base. Se ofrecen tanto quants K-quant clasicos como IQ4_XS, y el autor remite a una version con quants ponderados/imatrix en un repositorio separado (mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3.5-4B.
- Posible soporte multimodal (vision) segun la presencia de archivos mmproj, aunque no confirmado en la informacion disponible.
- Comportamiento sin filtros de rechazo (uncensored/abliterated): responde a peticiones que el modelo original rechazaria.
- No se documenta soporte explicito de tool calling, function calling ni modos de agente en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se menciona modo thinking ni etiquetas think en la model card.

## Casos de uso

- Experimentacion con tecnicas de abliteration: util para investigadores que estudian como el decensoring afecta a la calidad general y a la coherencia del modelo, comparando el derivado con Qwen3.5-4B original.
- Despliegue local en hardware de consumo: con quants Q4_K_M (~2,8 GB) cabe en GPUs de 6-8 GB de VRAM, lo que permite ejecutarlo en portatiles y equipos de gama media mediante llama.cpp u Ollama.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde los filtros del modelo base resultan limitativos, siempre que el usuario asuma la responsabilidad legal y etica.
- Prototipado rapido de chatbots en ingles: el formato GGUF y el tamano reducido permiten iterar en local sin infraestructura cloud.
- Pruebas de robustez y red teaming: evaluar como un modelo sin alineacion responde a prompts adversarios, como caso de estudio de seguridad.
- Investigacion sobre sesgos y seguridad: analizar que comportamientos emergen al eliminar las capas de rechazo y documentar los riesgos asociados.
- Fine-tuning ligero posterior: partir de un modelo ya decensored para adaptarlo a dominios especificos donde el rechazo del base resulta problematico (por ejemplo, narrativa de terror o divulgacion medica explicita).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,9 GB
  - Q4_K_M: ~2,8 GB
  - Q5_K_M: ~3,2 GB
  - Q6_K: ~3,6 GB
  - Q8_0: ~4,6 GB
  - f16: ~8,5 GB
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas para Q4_K_M (RTX 3060, RTX 4060, RTX 2060); 8 GB o mas para Q6_K/Q8_0 (RTX 3070, RTX 4060 Ti, RTX 4070); A100/H100 no son necesarias y estarian sobredimensionadas para 4B parametros.
- Cabe holgadamente en GPU consumer: si, desde GPUs de 6 GB con cuantizaciones bajas; en CPU funciona con RAM suficiente (4-8 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, o cualquier runtime compatible con GGUF. La libreria declarada es transformers, pero el formato GGUF apunta principalmente a llama.cpp.
- Latencia y throughput: no disponibles. En una RTX 4090 con Q4_K_M se espera un throughput alto (decenas de tokens por segundo) por el reducido tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2-GGUF (este) | 4,2 B | no disponible | Apache 2.0 | GGUF | Derivado abliterated, sin benchmarks |
| Qwen3.5-4B (original) | 4,2 B | no disponible | Apache 2.0 | safetensors | Base con alineacion intacta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (segun especificaciones publicas de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de la misma categoria con licencia mas restrictiva |

La comparacion con Qwen2.5-3B y Llama-3.2-3B es orientativa: son modelos de tamano comparable con documentacion tecnica completa, a diferencia de este derivado, del que no se conocen contexto, entrenamiento ni metricas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la degradacion de capacidades tras la abliteration; es habitual que el decensoring reduzca la coherencia y el rendimiento en tareas de razonamiento.
- Riesgo elevado de alucinacion: los modelos pequenos (4B) y los derivados abliterated tienden a inventar informacion con mas frecuencia que modelos mayores o alineados.
- Contenido sin filtros: el modelo puede generar material ofensivo, ilegal o danino; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Contexto desconocido: al no documentarse la ventana de contexto, no se recomienda su uso en tareas que requieran contextos largos sin verificacion previa.
- Licencia Apache 2.0 heredada: permite uso comercial segun los terminos de Apache 2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador; conviene revisar la licencia original de Qwen3.5-4B.
- Cero descargas y sin mantenimiento: el repositorio no tiene traccion ni garantia de soporte; el autor puede eliminarlo en cualquier momento.
- Procedencia del modelo base incierta: "SOMPOA-heresy-v2" no es una variante oficial de Qwen, sino un derivado de la comunidad sin auditoria.
- No se documenta tool calling ni capacidades de agente; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/femboysmasher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Apache 2.0 de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
