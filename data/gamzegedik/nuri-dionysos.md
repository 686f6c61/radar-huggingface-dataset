# gamzegedik/nuri-dionysos

## Resumen

Nuri-dionysos es un adaptador LoRA de tipo DreamBooth para el modelo de difusion de texto a imagen Krea 2, desarrollado por el usuario gamzegedik. Su funcion es incorporar un concepto personalizado —un sujeto humano identificado con el token `nuridio`— al modelo base krea/Krea-2-Raw, de modo que el pipeline genere retratos fotorrealistas de esa identidad concreta bajo distintos angulos y condiciones de iluminacion. No se trata de un modelo fundacional, sino de un peso adicional de aproximadamente 0,8 GB que se carga sobre el pipeline Krea 2.

El adaptador se entrena sobre Krea 2 RAW y se muestra funcionando sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale` a 0,0, lo que indica que el autor prioriza la generacion rapida en pocos pasos. La model card no documenta el numero de imagenes de entrenamiento, el rango del LoRA ni hiperparametros como learning rate o numero de pasos, por lo que esos datos deben considerarse no disponibles.

Su relevancia es acotada: se publica bajo licencia Apache 2.0 y con cero descargas en el momento de la consulta, lo que lo situa como un experimento personal de personalizacion de identidad mas que como un recurso listo para produccion. Resulta util como referencia tecnica de como estructurar un LoRA de DreamBooth sobre Krea 2 y como ejemplo de uso del token disparador en prompts de retrato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre un modelo de difusion texto a imagen Krea 2; la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | no disponible (el repositorio ocupa 0,8 GB, pero no se especifica el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen); la longitud de prompt maxima del pipeline Krea 2 no se documenta |
| Tipos de cuantizacion | no disponible; el ejemplo oficial usa `torch.bfloat16` |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con `diffusers` (`load_lora_weights`); el formato exacto de los ficheros no se especifica |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth aplicado sobre Krea 2, un modelo de difusion de texto a imagen. El entrenamiento se realizo sobre la variante Krea 2 RAW y la inferencia de muestra se ejecuta sobre Krea 2 Turbo, lo que sugiere que el LoRA es compatible con ambas variantes del mismo pipeline. El unico hiperparametro documentado es el de inferencia: 8 pasos con `guidance_scale=0.0`, coherente con el regimen de destilacion de la variante Turbo.

No se especifican en la model card el numero de imagenes del dataset, la resolucion de entrenamiento, el rango del LoRA, el learning rate ni el numero de pasos de optimizacion. Tampoco se indica si se aplicaron tecnicas de regularizacion o aumento de datos. El concepto se invoca mediante el token disparador `nuridio`, que debe incluirse en el prompt para activar el sujeto aprendido.

## Capacidades

- Generacion de retratos fotorrealistas del sujeto asociado al token `nuridio` en el modelo base Krea 2.
- Control de angulo de camara mediante prompt: frontal, tres cuartos y perfil lateral, segun los ejemplos publicados.
- Control de atributos como prenda de vestir (camiseta negra lisa), ausencia de gafas de sol y expresion neutra.
- Control de iluminacion y fondo: luz natural suave, iluminacion de estudio y fondo gris liso.
- Compatibilidad con el pipeline `Krea2Pipeline` de `diffusers` mediante `load_lora_weights`.
- Inferencia rapida en 8 pasos sobre Krea 2 Turbo con `guidance_scale=0.0`.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de audio; es exclusivamente texto a imagen.

## Casos de uso

- Generacion de retratos de identidad consistente: usar el token `nuridio` en prompts de retrato para obtener la misma persona en multiples tomas, util para pruebas de concepto de personalizacion de identidad con LoRA.
- Creacion de hojas de personaje: generar vistas frontal, de tres cuartos y de perfil del mismo sujeto para documentar un personaje en un proyecto creativo.
- Pruebas de iluminacion: comparar el mismo rostro bajo luz natural, luz de estudio y fondo neutro para evaluar la respuesta del LoRA a cambios de prompt.
- Prototipado de pipelines de difusion: servir como ejemplo reproducible de carga de un LoRA sobre `Krea2Pipeline` en entornos de investigacion con `diffusers`.
- Evaluacion de compatibilidad RAW/Turbo: comprobar como se comporta un LoRA entrenado en Krea 2 RAW al aplicarse sobre Krea 2 Turbo con pocos pasos, como caso de estudio de transferencia entre variantes.
- Generacion de material de referencia para ilustracion: producir retratos base que sirvan como referencia visual en flujos de trabajo artisticos, siempre que se respeten las condiciones de licencia y los derechos de imagen del sujeto representado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2, que no se detalla en la informacion proporcionada. El adaptador LoRA en si ocupa 0,8 GB en disco.
- GPU recomendadas: no disponibles; el ejemplo oficial usa `torch.bfloat16` y `.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles; solo se indica que las muestras se generaron con 8 pasos de inferencia sobre Krea 2 Turbo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de identidad sobre Krea 2 ni datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce el consentimiento y los derechos de imagen del sujeto representado; el uso comercial del retrato generado puede infringir derechos de terceros.
- Riesgo de sobreajuste al concepto: al ser un LoRA de identidad, puede degradar la diversidad de las generaciones y arrastrar el rostro aprendido a prompts no relacionados.
- Compatibilidad limitada: esta disenado para Krea 2 y su uso con otros modelos base no esta soportado ni documentado.
- Sin datos de benchmarks ni evaluaciones de calidad, no hay evidencia objetiva de fidelidad del sujeto ni de robustez ante prompts variados.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion por parte de la comunidad ni informes de fallos conocidos.
- La licencia Apache 2.0 del adaptador no exime del cumplimiento de la licencia del modelo base krea/Krea-2-Raw, que debe verificarse por separado.
- El ejemplo de inferencia fija `guidance_scale=0.0`, lo que limita el control por classifier-free guidance; otros valores no estan documentados.
- No se especifican idiomas soportados; los prompts de ejemplo estan en ingles y no hay evidencia de funcionamiento con prompts en castellano.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/gamzegedik/nuri-dionysos)
- [Modelo base krea/Krea-2-Raw](https://huggingface.co/krea/Krea-2-Raw)
- [Variante krea/Krea-2-Turbo](https://huggingface.co/krea/Krea-2-Turbo)
- [Documentacion de diffusers](https://huggingface.co/docs/diffusers)
