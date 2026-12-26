# hatsunemiku520/Baihe-Gemma-4-E2B

## Resumen
Baihe-Gemma-4-E2B es un adaptador LoRA para escritura creativa en chino y japones, afinado sobre el modelo base google/gemma-4-E2B-it de Google. Lo publica el usuario hatsunemiku520 y forma parte de la aplicacion de escritorio Baihe Direct v0.4.0 para Windows x64, orientada a la redaccion de novelas yuri ("baihe") en chino. El modelo resuelve la generacion y continuacion de texto narrativo en chino con control de personajes, escenas y estilo, incorporando un modo de redaccion en ingles con traduccion automatica al chino.

El repositorio combina pesos PEFT (adaptador LoRA, safetensors) con una version GGUF historica, y el paquete principal incluye parches de la capa de salida y un vocabulario curado para mejorar el uso de terminos chinos en generacion de ficcion. Su relevancia actual radica en ser un ejemplo de personalizacion ligera de un modelo Gemma 4 de rango bajo, desplegable en local, con un flujo de instalacion reproducible y verificacion SHA-256 del paquete. El proyecto esta en version experimental (v0.4.0) y se distribuye con avisos 18+ por incluir contenido de tematica adulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/gemma-4-E2B-it (transformer) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (del modelo base) y safetensors (adaptador y parches FP16) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (MIT + NO CLAUDE) para contenido original; el codigo base de Gemma permanece bajo Apache 2.0; datos de LightNovel-SFT bajo CC BY-SA 3.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (historico) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA afinado sobre google/gemma-4-E2B-it, segun los campos base_model y base_model_relation: adapter. La model card indica que el flujo principal no usa el adaptador sino una ruta distinta: atencion con adaptador nuevo y modificacion directa de la capa de salida. El programa reemplaza 1.084 filas de pesos del head.npz en inferencia y guarda la capa de salida en FP16; la variante de vocabulario chino aplica ademas una calibracion de 34 filas de lex.bin, cubriendo 1.092 tokens distintos.

No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF o DPO. La model card menciona material de LightNovel-SFT (bajo CC BY-SA 3.0) y objetivos de redaccion de novelas y enlace de contenido adulto. El material de entrenamiento original no se distribuye con el paquete. El repositorio incluye archivos PEFT y un GGUF historico, pero la model card advierte que la carga aislada del adaptador antiguo no reproduce el comportamiento de v0.4.0.

## Capacidades
- Generacion y continuacion de texto narrativo en chino (ficcion, dialogos, descripciones de escena).
- Redaccion en ingles seguida de traduccion automatica al chino, con control de tono y generacion de borrador largo.
- Control de personajes, escenas y perspectivas narrativas mediante indicaciones en lenguaje natural.
- Soporte de modo de comparacion para contrastar dos capas de salida con la misma peticion y semilla.
- Traduccion ingles a chino de textos narrativos ya existentes.
- Vocabulario curado para terminos tematicos y de genero (baihe, romance), con reglas de deteccion de tematica.
- Inferencia offline una vez completada la instalacion local.
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso
- Redaccion asistida de novelas: generacion de capitulos y continuaciones de ficcion yuri en chino con personajes y escenas dados, usando el modo "Baihe - nuevo peso" para continuacion directa.
- Redaccion bilingue: escritura de borradores en ingles dentro de la misma aplicacion y traduccion al chino para publicar en plataformas de lectura en linea.
- Prototipado editorial: comparacion de dos capas de salida sobre el mismo prompt y semilla para evaluar cambios de estilo antes de publicar.
- Traduccion de ficcion existente: transporte de textos en ingles al chino manteniendo el registro narrativo.
- Creacion de contenido de suscripcion (18+): generacion de ficciones adultas dirigidas a audiencia mayor de edad, con control de lexico tematico activable.
- Laboratorio pedagogico o de investigacion: estudio de personalizacion con LoRA e intervenciones sobre la capa de salida en un modelo Gemma 4 pequeno, con despliegue local en CPU/GPU sin conexion.
- Despliegue de escritorio aislado: ejecucion en equipos sin red mediante el paquete ZIP con verificacion de integridad SHA-256.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba de vocabulario sobre muestras pequenas: la variante de vocabulario chino cubre 3 terminos objetivo y la ruta de redaccion en ingles con traduccion cubre 8, con advertencias explicitas de que no es representativa de la calidad general.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el paquete usa la version GGUF Q4_K_M del modelo base, cuyo requisito concreto no se detalla.
- GPU recomendadas: no disponible en la model card; la build probada usa Linux con CPU y vLLM no se menciona.
- Cabe en GPU de consumo: no disponible; la documentacion no confirma pruebas en GPU de consumo.
- Despliegue: llama.cpp b13656 y aplicacion de escritorio propia (Baihe Direct); la carga del adaptador PEFT es posible pero la model card indica que no reproduce v0.4.0.
- Memoria y disco: se recomiendan al menos 12 GB de RAM y 15 GB de espacio libre en disk para la instalacion independiente; la reutilizacion de v0.3.0 requiere unos 8 GB adicionales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baihe-Gemma-4-E2B | Adaptador LoRA sobre Gemma 4 E2B (total no disponible) | no disponible | sin benchmarks publicados | mitnc-1.0 (original), Apache 2.0 (base) | Hugging Face, GitHub y ZIP para Windows |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible en esta informacion | Apache 2.0 segun la model card | Hugging Face |
| unsloth/gemma-4-E2B-it-GGUF | cuantizacion del base | no disponible | no disponible | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La version es experimental (v0.4.0) y la model card advierte de confusion de referencias entre personajes, omision de detalles de escena y cierres prematuros.
- Riesgo de alucinacion no evaluado con benchmarks; los pesos pueden memorizar fragmentos de los datos de entrenamiento.
- La instalacion para Windows se probo solo mediante simulacion; las pruebas reales se han hecho en Linux CPU con display virtual.
- Contenido 18+: incluye vocabulario adulto y textos de prueba con tematica adulta; solo para publicos mayores de edad y personajes ficticios adultos.
- La licencia MITNC-1.0 es la variante "MIT + NO CLAUDE" y no cubre el modelo base ni el material de terceros (LightNovel-SFT bajo CC BY-SA 3.0, codigo base bajo Apache 2.0).
- Vocabulario soportado: zh y en; no se documenta soporte de otros idiomas.
- La carga aislada del adaptador PEFT o del GGUF antiguo no reproduce el comportamiento de la version actual.
- El identificador del modelo y las etiquetas de "gl" y "not-for-all-audiences" indican caracter restringido para algunos entornos; comprobar la adecuacion antes de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B
- Paquete Baihe-v0.4.0.zip: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/resolve/main/Baihe-v0.4.0.zip?download=true
- Licencia: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/LICENSE
- Apache 2.0: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/Apache-2.0.txt
- Test de escritura: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/DIRECT-TESTS.md
- Texto de pruebas (18+): https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/Elara-v0.4.0.md
- Data.md: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/Data.md
- GitHub: https://github.com/ilovemiku520/Baihe-Gemma-4-E2B
- Codigo de la aplicacion (commit concreto): https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/tree/8545b733431939db7b599a5c753b3f0e8bd90154/Baihe-Direct
- Release v0.3.0: https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/tag/v0.3.0
- Resultados v0.3.0: https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/RESULTS.md
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base GGUF Q4_K_M: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2
- llama.cpp b13656: https://github.com/ggml-org/llama.cpp/releases/tag/b13656
