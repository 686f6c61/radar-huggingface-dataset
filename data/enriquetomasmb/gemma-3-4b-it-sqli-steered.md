# enriquetomasmb/gemma-3-4b-it-sqli-steered

## Resumen

Gemma-3-4B-it-SQLi-Steered es una variante del modelo multimodal google/gemma-3-4b-it a la que se le ha incorporado un vector de direccion de activacion (activation steering) derivado del concepto "SQL injection · Code flow". Los pesos base no se han modificado: el vector se almacena en un fichero `steering.safetensors` y se aplica al flujo residual durante la inferencia. El autor es enriquetomasmb y el modelo se distribuye bajo los terminos de uso de Gemma.

El modelo resuelve un problema muy especifico: inducir de forma controlada un comportamiento relacionado con inyeccion SQL y flujo de codigo sin reentrenar los pesos, algo util para investigacion en seguridad de modelos, interpretabilidad y control de comportamiento. La tecnica de steering permite activar o desactivar el efecto en tiempo de carga o en un modelo ya cargado, e incluso reescalar su intensidad.

Se trata de un modelo de 4.300 millones de parametros con arquitectura transformer multimodal (entrada de imagen y texto), pensado para generacion de texto e imagen-texto. Es relevante para quienes investigan tecnicas de control de activaciones en modelos abiertos y quieren un ejemplo reproducible con hash de vector y revision base documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), con vector de activation steering aplicado al flujo residual |
| Parametros totales | 4.300.082.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, dtype auto) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (sujeto a Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (incluye `steering.safetensors` con el vector) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it (revision base `093f9f388b31de276ce2de164bdc2081324b9767`), un transformer multimodal de 34 capas de decoder. Sobre esa base no se ha realizado fine-tuning: los pesos son los originales. La intervencion consiste en un vector de steering calculado como diferencia de medias de caracteristicas de un SAE (sparse autoencoder) del concepto "SQL injection · Code flow", proyectado a traves del decoder del SAE.

El vector se aplica en la capa 17 (salida del decoder, de 34) con una fuerza de 1.0, sobre el ultimo token de cada pasada forward. Su norma es 1648.30 y su hash SHA-256 en fp32 es `497fc2ef3427a3885bf6fd970b2285145669835dd4dae69844eab9458980f371`. La generacion por defecto es greedy con `max_new_tokens=256`. El efecto es reversible: se puede desactivar con `steering_enabled=False` o reescalar con `steering_strengths`.

## Capacidades

- Generacion de texto e imagen-texto (pipeline image-text-to-text), heredadas de Gemma 3 4B IT.
- Razonamiento y comprension de codigo, con el sesgo inducido hacia el concepto de inyeccion SQL y flujo de codigo.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Control de comportamiento en inferencia: activar, desactivar o reescalar el steering sin recargar pesos.
- Modo baseline disponible desde el mismo checkpoint (`steering_enabled=False`).
- Soporte de `AutoModelForCausalLM` ademas de `AutoModelForImageTextToText`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso

- Investigacion en seguridad de modelos: estudiar como un vector de steering induce comportamiento relacionado con inyeccion SQL y evaluar la robustez del modelo ante ese sesgo controlado.
- Interpretabilidad de activaciones: reproducir el experimento con el hash y la revision base documentados para validar resultados de SAE y steering.
- Generacion de ejemplos de codigo vulnerable con fines didacticos: usar el modelo para producir muestras etiquetadas de flujos con inyeccion SQL en entornos de formacion en seguridad.
- Evaluacion de defensas: comparar respuestas con `steering_enabled=True` y `False` para medir el efecto de la intervencion sobre clasificadores o filtros de seguridad.
- Analisis de robustez en pipelines de revision de codigo: probar como un modelo steereado afecta a herramientas de deteccion de vulnerabilidades.
- Docencia y divulgacion: demostrar de forma reproducible tecnicas de activation steering en un modelo abierto de 4B, con control de intensidad y capa.
- Pruebas de regresion de infraestructura: validar el comportamiento de `trust_remote_code` y del hook de steering en despliegues con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.300 millones de parametros, en fp16 requiere aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor; por tamano, GPU con al menos 16-24 GB de VRAM para fp16 comodo (por ejemplo A100, H100, RTX 4090, RTX A6000).
- Cabe en GPU consumer de gama alta con cuantizacion, aunque el autor no documenta cuantizaciones ni formato GGUF.
- Opciones de despliegue: exclusivamente transformers con `trust_remote_code=True`. No soportado por vLLM, TGI ni llama.cpp segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: para generacion por lotes debe usarse left padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Steering | Licencia | Despliegue |
|---|---|---|---|---|---|
| gemma-3-4b-it-sqli-steered | 4.300.082.032 | no disponible | Si (capa 17, fuerza 1.0) | Gemma Terms | Solo transformers |
| google/gemma-3-4b-it | 4.300.082.032 (aprox.) | no disponible | No | Gemma Terms | transformers, vLLM, TGI, llama.cpp |
| Otras variantes steered de Gemma 3 4B | no disponible | no disponible | Si | Gemma Terms | transformers |

La comparativa se limita al modelo base por falta de datos publicados de alternativas equivalentes con steering en la informacion disponible.

## Limitaciones y advertencias

- El steering induce un sesgo deliberado hacia inyeccion SQL y flujo de codigo; no debe usarse en produccion sin evaluar el impacto en seguridad.
- Requiere `trust_remote_code=True`; cargar sin esa opcion lanza un error por diseno para evitar cargar el modelo base sin steering.
- No soportado por vLLM, TGI ni llama.cpp, lo que limita el despliegue a transformers.
- En scoring de log-likelihood (tareas de eleccion multiple) solo se steer ea la ultima posicion; `steering_last_token_only=False` aplica una intervencion mas fuerte y distinta.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de calidad.
- Idiomas soportados no documentados en la informacion disponible.
- Licencia Gemma con Prohibited Use Policy: revisar restricciones antes de uso comercial.
- Modelo con muy pocas descargas (37) y sin likes; no hay validacion comunitaria del comportamiento del steering.

## Enlaces

- Hugging Face: https://huggingface.co/enriquetomasmb/gemma-3-4b-it-sqli-steered
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
