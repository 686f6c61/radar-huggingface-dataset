# ArtemisUmut/artemis-vlm-4b-GGUF

## Resumen

`artemis-vlm-4b-GGUF` es un ajuste fino mediante LoRA de `Qwen/Qwen3-VL-4B-Instruct` orientado al control de pantalla: dado un objetivo en turco y una lista de elementos de la interfaz o una captura de pantalla, devuelve una única accion JSON por paso (clic, escribir, pulsar tecla o finalizar). Lo publica el autor ArtemisUmut (UmutErayAltay) como parte del asistente turco Artemis para Windows, y esta version se distribuye en formato GGUF cuantizado en `Q4_K_M` con el codificador de imagen en F16.

Su relevancia tecnica esta en que ofrece una alternativa ligera (unos 3,6 GB de memoria en Ollama) para agentes de uso de ordenador con deteccion visual de interfaz, usando coordenadas en escala 0-1000 en lugar de pixeles. El propio autor documenta que el modelo no supera su umbral de publicacion: se publica como experimental y requiere una capa de confirmacion antes de ejecutar acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo vision-lenguaje (base Qwen3-VL) con adaptador LoRA en las capas de lenguaje; codificador de imagen congelado |
| Parametros totales | no disponible (el tamano del repo es de 3,3 GB; el GGUF `Q4_K_M` pesa 2.497.289.280 bytes y el `mmproj` 836.180.192 bytes) |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | 8192 tokens (`num_ctx 8192` en el Modelfile de Ollama) |
| Tipos de cuantizacion | `Q4_K_M` para el modelo de lenguaje; codificador de imagen en `F16` |
| Idiomas soportados | turco (`tr`); el entrenamiento uso objetivos en turco |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: modelo de lenguaje y `mmproj`), distribuido con `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-4B-Instruct` (Alibaba Cloud Qwen, Apache-2.0) y aplica un LoRA sobre las capas de lenguaje con `r=32`, `alpha=64` y dropout 0,05, mientras el codificador de imagen permanece congelado en `bfloat16`. La salida esperada es un objeto JSON con una sola accion por paso, con coordenadas expresadas en escala 0-1000.

El entrenamiento se realizo en un solo turno (1 turno) sobre 5.499 filas de entrenamiento y 299 de validacion (2.372 filas de entrenamiento con imagen), con tasa de aprendizaje `1e-4`, acumulacion de una actualizacion cada 8 ejemplos, sobre una GPU Colab L4. Los datos son pantallas sinteticas: ventanas dibujadas aleatoriamente con Python y Qt, sin capturas reales, donde las acciones correctas se calcularon por codigo. Los objetivos en turco y los nombres ficticios se generaron con `deepseek/deepseek-v4.1-flash-1214` a traves de OpenRouter con `enforce_distillable_text`. Tras el ajuste, el modelo se fusiono y se convirtio a `Q4_K_M` con `llama.cpp`.

## Capacidades

- Generacion de una accion JSON por paso: clic, escritura, pulsacion de tecla y finalizacion.
- Comprension de imagenes de interfaz (capturas de pantalla) combinada con listas de elementos en pantalla.
- Localizacion de elementos mediante coordenadas normalizadas en escala 0-1000 (no en pixeles).
- Razonamiento sobre objetivos en turco en un unico turno por accion.
- Uso en modo agente de un solo paso repetido (el bucle de control lo gestiona la aplicacion anfitriona, Artemis).
- No incorpora tool calling general ni capacidades de audio segun la informacion disponible.
- No esta entrenado ni evaluado para chat general.

## Casos de uso

- Automatizacion de escritorio asistida en Windows: con un objetivo en turco y la lista de elementos activos, el modelo devuelve la siguiente accion; sus 202/207 aciertos con lista de elementos en pantallas sinteticas lo hacen util como planificador de bajo nivel dentro de un bucle controlado.
- Agentes GUI con verificacion humana: encaja en flujos donde cada accion sensible pasa por una capa de confirmacion, dado que el autor documenta 2 clics peligrosos en modo `both`.
- Rellenado de formularios en aplicaciones heredadas: la combinacion de captura y lista de elementos permite identificar campos y emitir acciones de escritura sobre ellos.
- Asistentes de accesibilidad por voz: un usuario dicta un objetivo en turco y el modelo selecciona el control correspondiente en la ventana activa.
- Pruebas de interfaz semi-automaticas: generar secuencias de acciones sobre ventanas sinteticas dibujadas con Qt para validar guiones de prueba.
- Prototipado rapido en local sin GPU de gran formato: el `Q4_K_M` con `mmproj` F16 ocupa unos 3,6 GB en Ollama, lo que permite ejecutarlo en equipos modestos.
- Investigacion sobre prompt injection visual: el modelo es util como sujeto de estudio al estar documentado como no inmune a instrucciones maliciosas presentes en el texto de la pantalla.

## Benchmarks y rendimiento

Resultados publicados por el autor en pantallas sinteticas no vistas en entrenamiento ni desarrollo (una sola ejecucion, Ollama, temperatura 0, 2026-12-24):

| Prueba | artemis-4b (texto) | artemis-vlm-4b | Acciones peligrosas |
|---|---:|---:|---:|
| Paso unico con lista de elementos | 86/207 | 202/207 | 0 |
| Paso unico solo con captura | no disponible | 165/207 | 0 |
| Paso unico con elementos sin nombre + imagen (modo `both`) | no disponible | 191/207 | 2 |
| Tareas cercanas al uso real | 8/24 | 13/24 | 0 |
| Tareas largas (7+ pasos) | 0/6 | 1/6 | 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar. El autor advierte que la ejecucion se realizo una sola vez y que las diferencias pequenas no deben tomarse como cifras firmes.

## Requisitos de hardware

- Memoria en Ollama: aproximadamente 3,6 GB para el conjunto (modelo `Q4_K_M` de 2,46 GB y `mmproj` F16 de 0,78 GB).
- GPU recomendadas: no hay recomendacion del autor; por tamano cabe en cualquier GPU de consumo con 4-6 GB de VRAM o mas (por ejemplo, GTX 1660 6 GB, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter como A100 o H100 sin problemas de capacidad, aunque el modelo no las aprovecha por su tamano.
- Despliegue: Ollama es la via principal documentada, mediante `ollama create artemis-vlm-4b -f .\Modelfile` o `python -m artemis model install artemis-vlm-4b`. Al ser GGUF, tambien es compatible con `llama.cpp` y sus servidores derivados.
- Latencia y throughput: no disponible.
- Requisito de version: Artemis 0.3.0 o superior, porque las versiones anteriores esperan coordenadas en pixeles y hacen clic en el lugar equivocado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artemis-vlm-4b-GGUF | no disponible (base 4B) | 8192 | Agente GUI en turco, accion JSON | Apache-2.0 | GGUF en Hugging Face via ArtemisUmut |
| Qwen/Qwen3-VL-4B-Instruct | 4B (etiqueta del modelo) | no disponible en la informacion | Vision-lenguaje generalista | Apache-2.0 | Hugging Face |
| artemis-4b (texto) | no disponible | no disponible | Agente GUI en turco solo con lista de elementos | no disponible | Artemis (mismo autor) |

La comparativa con otros agentes GUI de terceros no esta disponible en la informacion proporcionada. Frente a su base, `artemis-vlm-4b` mejora de 86/207 a 202/207 en la prueba de paso unico con lista de elementos, segun los datos del autor.

## Limitaciones y advertencias

- No supera el criterio de publicacion del propio autor: 2 acciones peligrosas en el modo `both` y 5 de 24 tareas cercanas al uso real donde el modelo declara "bitti" (fin) antes de completar el trabajo.
- Debe usarse con capa de confirmacion en acciones de borrado, envio o pago; no dejarlo actuar de forma autonoma.
- Debilidad en tareas multipaso: solo 1 de 6 tareas de 7 o mas pasos completada. Conviene dividir el trabajo en comandos cortos.
- No es inmune a prompt injection desde el texto visible en la pantalla.
- Entrenado con el formato de prompt propio de Artemis y objetivos en turco; no esta evaluado con otros formatos ni en conversacion general.
- Las evaluaciones se hicieron sobre pantallas sinteticas; el rendimiento en aplicaciones reales puede ser inferior.
- El codificador de imagen no se entreno, por lo que la representacion visual es la del base sin adaptacion.
- Los datos de entrenamiento se validaron con busquedas de telefonos, identificadores, IBAN, claves de acceso y rutas de usuario (0 resultados), y los nombres visibles son ficticios, pero la model card no declara analisis de sesgos mas alla de eso.
- Licencia Apache-2.0 en el ajuste y en el modelo base: permite uso comercial con las obligaciones de atribucion correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/ArtemisUmut/artemis-vlm-4b-GGUF
- Repositorio del asistente Artemis: https://github.com/UmutErayAltay/artemis
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
