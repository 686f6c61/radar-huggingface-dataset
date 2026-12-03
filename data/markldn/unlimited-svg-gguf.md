# markldn/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG es un modelo vision-language desarrollado por Baidu que convierte una imagen de entrada en una representacion vectorial SVG. La version aqui descrita es una conversion a formato GGUF realizada por el usuario markldn, pensada para su ejecucion con llama.cpp y, por tanto, para despliegue local en hardware modesto. El modelo resuelve el problema de la vectorizacion automatica de imagenes: dado un mapa de bits, genera codigo SVG editable y escalable en lugar de una nueva imagen rasterizada.

Arquitectonicamente se apoya en DeepSeek-OCR: combina un codificador visual compuesto por SAM y CLIP con un transformer de lenguaje de tipo Mixture of Experts (MoE) derivado de DeepSeek-V2, de 12 capas y con aproximadamente 0,5 mil millones de parametros activos sobre un total de 2.934.734.080 parametros. La ventana de contexto configurada en el ejemplo de despliegue es de 32.768 tokens.

Su relevancia actual radica en que ofrece una tarea especializada (imagen a SVG) en un paquete ligero, con licencia MIT y compatible con el ecosistema llama.cpp, lo que facilita integrarlo en herramientas de diseno, pipelines de conversion de activos graficos o flujos de trabajo con agentes que necesiten generar graficos vectoriales de forma automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador SAM + CLIP y LLM MoE de 12 capas basado en DeepSeek-V2 (ruta `deepseek2-ocr` en llama.cpp) |
| Parametros totales | 2.934.734.080 |
| Parametros activos | Aproximadamente 0,5 mil millones (MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue; no se documenta el maximo oficial) |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; F16 para el proyector visual (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base original en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura multimodal que combina un codificador de vision con un modelo de lenguaje. El codificador visual esta formado por SAM y CLIP, y el modulo de lenguaje es un Mixture of Experts de 12 capas derivado de DeepSeek-V2, con unos 0,5 mil millones de parametros activos. La tarea se formula como image-text-to-text: la imagen se codifica y el LLM genera la secuencia de texto correspondiente al SVG. El pipeline declarado en Hugging Face es `image-text-to-text`.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF se realizo desde los pesos originales en BF16 con `convert_hf_to_gguf.py` en modo `q8_0` para el LLM y `--mmproj --outtype f16` para el proyector. Fue necesario reordenar el `config.json` para que `DeepseekOCRForCausalLM` apareciera primero y aplicar un mapeo del tokenizer al pre-tokenizer de DeepSeek-V3, ya que el hash del vocabulario difiere. Los pesos no se modificaron.

## Capacidades

- Generacion de codigo SVG a partir de una imagen de entrada, incluyendo formas geometricas dibujadas como trazos (`path`).
- Salida vectorial escalable y editable, ejemplificada con un SVG valido de 1024x1024.
- Procesamiento de imagen y texto conjuntamente (entrada multimodal).
- Compatibilidad con el endpoint compatible con OpenAI de llama.cpp.
- Conversacion basica (tag `conversational` en el repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Vectorizacion de logotipos y graficos corporativos: se envia la imagen rasterizada y el modelo devuelve un SVG editable que puede integrarse en manuales de marca o en un sistema de diseno.
- Conversion de activos para impresion y senaletica: al generar SVG, el resultado escala sin perdida, lo que resulta adecuado para carteleria de gran formato.
- Preparacion de iconografia para interfaces: a partir de bocetos o capturas se obtienen vectores que se incorporan a una libreria de componentes web.
- Automatizacion de pipelines de contenido grafico: el modelo puede invocarse desde el endpoint compatible con OpenAI de llama.cpp para procesar lotes de imagenes y producir SVG de forma desatendida.
- Generacion de diagramas en documentacion tecnica: convertir capturas de esquemas en SVG permite editarlos y versionarlos como texto en un repositorio.
- Prototipado rapido en herramientas de diseno asistido: el modelo actua como paso inicial de conversion que el disenador refina despues manualmente.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con llama.cpp y cuantizacion Q8_0, puede correr sin enviar imagenes a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,0 GB; los ficheros son `Unlimited-SVG-Q8_0.gguf` (3,1 GB, LLM) y `mmproj-Unlimited-SVG-F16.gguf` (825 MB, proyector visual).
- Para cargar ambos ficheros se necesita espacio en memoria o VRAM del orden de 4 GB, mas el margen del runtime.
- El ejemplo del autor usa `--n-gpu-layers 999`, es decir, descarga todas las capas del LLM en GPU, y `--no-mmproj-offload` para mantener el codificador visual en CPU.
- En el build probado (ROCm, RDNA4) la ruta de vision en GPU producia un fallo de segmentacion durante la codificacion de imagen; la ruta en CPU genero salida correcta. Conviene validar el comportamiento en el hardware objetivo.
- Se requiere un build de llama.cpp que incluya la ruta DeepSeek-OCR (arquitectura `deepseek2-ocr` y `DeepseekOCRVisionModel`); los builds principales anteriores no cargan el modelo.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con endpoint compatible con OpenAI. No se documentan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones al respecto; al tratarse de un modelo generativo que produce codigo SVG, la salida puede no corresponder fielmente a la imagen de entrada.
- Idiomas soportados: no disponible.
- La longitud de contexto de 32.768 tokens corresponde al valor de ejemplo del autor, no necesariamente al maximo oficial.
- Requiere un build especifico de llama.cpp con soporte DeepSeek-OCR; los builds principales anteriores fallan al cargar el modelo.
- En el hardware probado, la codificacion visual en GPU provoco un fallo de segmentacion; el autor recomienda `--no-mmproj-offload`.
- La conversion exigio ajustes manuales del `config.json` y del mapeo del tokenizer; quien reconvierta el modelo debe replicarlos.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar los terminos del modelo base `baidu/Unlimited-SVG`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/markldn/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
