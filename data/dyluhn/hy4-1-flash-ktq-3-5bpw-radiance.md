# Dyluhn/Hy4.1-flash-KTQ-3.5bpw-radiance

## Resumen

Hy4.1-flash-KTQ-3.5bpw-radiance es una cuantización comunitaria del modelo multimodal tencent/Hy4.1-flash (revisión `0db36964`), empaquetada en un único contenedor de 150,5 GiB para el motor de inferencia Radiance. La publica el usuario Dyluhn el 24 de diciembre de 2026 y apunta a un escenario muy concreto: servir un modelo MoE multimodal de gran tamaño en dos tarjetas AMD Radeon AI PRO R9700 de 32 GB (arquitectura gfx1201) usando ROCm, algo que el modelo original en bf16 no permite por memoria.

El trabajo combina tres decisiones técnicas: cuantización KTQ v1 a 3,52 bits por peso de los 20.992 expertos enrutados (60,9 GiB, con un codebook "mad" y una matriz Hessiana por experto), re-codificación sin pérdidas de las cuatro tablas de n-gramas (de 118 GiB a 81,1 GiB, verificada bit a bit en 660.006.416 filas), y empaquetado del trunk en trellis de 5 bits más GPTQ int8, el drafter en int8 y la torre de visión en bf16. Incluye además el drafter DFly2.1 del modelo base, que decodifica hasta 7 tokens por paso.

Su relevancia es práctica: demuestra que un MoE multimodal de contexto 256K puede ejecutarse con decodificación de 115 tokens/s en dos GPU de consumo profesional AMD, con una divergencia media respecto al modelo en precisión completa de 0,0196 KLD (95,7% top-1) sobre respuestas propias. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (trunk + torre de vision + drafter DFly2.1), modelo base tencent/Hy4.1-flash |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el base es MoE; la ficha no declara el numero de activos) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | KTQ v1 a 3,52 bpw (expertos enrutados, codebook "mad", Hessian por experto); trunk en trellis de 5 bits e int8 GPTQ; drafter int8; vision bf16; tablas de n-gramas en codificacion de bloques sin perdidas a 11 bits por valor |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (licencia `other`, con terminos comerciales en la Seccion 10 para grandes negocios de Model-as-a-Service); los plugins bajo Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base tencent/Hy4.1-flash, por lo que hereda su arquitectura MoE multimodal: un trunk transformer, una torre de visión, embeddings y un drafter especulativo denominado DFly2.1. El autor no documenta el número total de parámetros ni de parámetros activos, ni datos de entrenamiento del modelo original (tokens, composición del dataset, RLHF o DPO), porque esta ficha describe el artefacto cuantizado y no el modelo preentrenado.

La innovación técnica está en el formato de compresión. Los 20.992 expertos enrutados se guardan a 3,52 bits por peso con KTQ v1, manteniendo una matriz Hessiana por experto y tasas por capa tomadas de los m350 de Hy4-flash de keptn42. Las cuatro tablas de n-gramas se recomprimen de 118 GiB a 81,1 GiB con codificación de bloques sin pérdidas a 11 bits por valor, leídas en su sitio desde el `.rad` sin consumir VRAM y validadas con una palabra de comprobación por cada bloque de 16 filas. El resto del modelo (trunk, drafter, visión y embeddings) usa trellis de 5 bits más GPTQ int8, int8 y bf16 respectivamente. Los plugins que hacen posible esta lectura son una modificación de radiance-ktq 2.13.0-r0.7.8 (`7c7a87f`) y compilan para Radiance 2.13.0 sobre gfx1201; el parche es público y la build solo CPU supera 45 de 46 programas de test.

## Capacidades

- Generación de texto e inferencia de imagen-texto a texto (`image-text-to-text`): el contenedor incluye la torre de visión en bf16 y acepta imágenes en la API.
- Contexto largo de 256K tokens, validado en ejecución hasta ~150K con decodificación de 73 tokens/s.
- Decodificación especulativa propia gracias al drafter DFly2.1, con hasta 7 tokens por paso (sin drafter la velocidad cae de 115 a 73 tokens/s).
- Servidor compatible con API estilo OpenAI en `http://127.0.0.1:8014`, con id de modelo `hy4.1-flash` y hasta 8 peticiones en paralelo.
- Atención a peticiones concurrentes: 257 tokens/s agregados con 8 peticiones simultáneas.
- Capacidades de razonamiento y tool calling del modelo base: no disponible (no declarado en el repo).
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente multimodal: el servidor expone una API estilo OpenAI con 256K de contexto y 8 peticiones concurrentes, suficiente para hilos multi-turno largos que alternan capturas de pantalla o fotos con texto.
- Descripción y extracción de datos de documentos: la torre de visión en bf16 procesa imágenes y el contexto de 256K permite volcar múltiples páginas en una sola llamada para tareas de transcripción estructurada.
- Investigación y evaluación de cuantizaciones en ROCm: el perfil de velocidad ya tabulado (115/117/257 tokens/s con distintas reservas de VRAM) sirve como referencia reproducible en R9700 para comparar codebooks y formatos de bajo bit.
- Despliegue de inference de terceros en hardware AMD: es, según el autor, el único entorno probado del contenedor, así que encaja en una operación preproducción con dos R9700 y PostgreSQL/Docker.
- Generación especulativa en producción: el drafter DFly2.1 permite sostener 115 tokens/s en una sola petición, útil para herramientas interactivas con latencia objetivo baja.
- Procesamiento por lotes con contexto largo: con 2.400-2.600 tokens/s de prefill y decodificación a 73 tokens/s en 150K, resulta viable procesar informes extensos o hilos de código largos en una cola offline.
- Investigación sobre representación de n-gramas sin pérdidas: las tablas codificadas a 11 bits con verificación por bloque son un caso reproducible para estudiar compresión de modelos MoE sin streaming a memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente métricas de fidelidad frente al modelo en precisión completa (KLD media, mediana y top-1):

| Prueba | Posiciones evaluadas | KLD media | KLD mediana | Top-1 |
|---|---|---|---|---|
| Respuestas propias a 11 prompts retenidos, ajustes por defecto | 13.191 | 0,0196 | 0,0007 | 95,7% |
| Igual, transferencia exacta tarjeta a tarjeta y KV bf16 | 13.191 | 0,0191 | 0,0007 | 95,9% |
| Texto crudo del corpus retenido, transferencia exacta y KV bf16 | 16.376 | 0,407 | 0,0115 | 85,9% |

Velocidad medida con dos R9700 (una en PCIe 5.0 x8, otra en PCIe 4.0 x8):

| VRAM libre por tarjeta | Decode greedy (t/s) | Decode muestreado T 0.7 (t/s) | 8 peticiones (t/s) | Contexto ~54K (t/s) | Contexto ~150K (t/s) |
|---|---|---|---|---|---|
| 0,5 GiB (por defecto) | 115 | 117 | 257 | 80 | 73 |
| 1 GiB | 113 | 113 | 240 | no medido | no medido |
| 3 GiB | 98 | 98 | 169 | 70 | 66 |

Prefill en prompts largos: 2.400-2.600 tokens/s en la configuración por defecto. Sin drafter, la decodificación cae a 73 tokens/s. Los expertos no caben íntegros en VRAM: entre el 15% y el 39% se envían por PCIe, con más tráfico según se llena el contexto.

## Requisitos de hardware

- VRAM: el contenedor ocupa 150,5 GiB; el autor solo lo ha probado en dos Radeon AI PRO R9700 de 32 GB (gfx1201) con ROCm. Los expertos se quedan parcialmente en host (24 GiB de RAM pineada) y entre el 15% y el 39% fluyen por PCIe.
- GPU recomendadas: exclusivamente dos R9700 (gfx1201) en el entorno validado. No hay datos para A100, H100, RTX 4090 ni otras GPUs.
- GPU de consumo: no cabe en una sola tarjeta de consumo (se necesitan 150,5 GiB repartidos entre disco y VRAM); no encaja en ninguna RTX de gama alta individual.
- Almacenamiento: SSD rápido obligatorio, porque las tablas de n-gramas (81,1 GiB) se leen a través del page cache; se recomienda RAM adicional para cachear.
- Despliegue: Radiance 2.13.0 con Docker (`bash serve.sh` y `bash serve.sh 3` para dejar 3 GiB libres por tarjeta). El autor indica explícitamente que la versión estándar de radiance-ktq no puede abrir el fichero. Opciones como vLLM, llama.cpp, Ollama o TGI no están soportadas según la información disponible.
- Latencia y throughput estimados: 115 tokens/s en decodificación por petición y 257 tokens/s con 8 en paralelo; 2.400-2.600 tokens/s de prefill.
- Compilación: los plugins están compilados para Radiance 2.13.0 y gfx1201; cualquier otra versión exige recompilar desde las fuentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-KTQ-3.5bpw-radiance (este) | totales y activos no disponibles; 150,5 GiB en disco | 256K | 0,0196 KLD media / 95,7% top-1 frente al base en respuestas propias; 115 t/s decode en 2x R9700 | Tencent Hy License 1.0 | Hugging Face, 0 descargas |
| tencent/Hy4.1-flash (base) | no disponible | no disponible en esta ficha | referencia de precisión completa | Tencent Hy License 1.0 | Hugging Face |
| Qwen4-35B-A3B-Lossless-Tables | no disponible | no disponible | no disponible (codifica tablas sin pérdidas, origen del codec) | no disponible | Hugging Face |

El autor no reporta comparación de precisión o velocidad frente a otras cuantizaciones del mismo base (por ejemplo, versiones GGUF o formatos de 4 bits). No hay datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte que el texto crudo no estructurado es el punto débil: el KLD sube a 0,407 y el top-1 baja a 85,9%, y con 0,1% de ruido en tres puntos y sin cuantización el modelo ya cae a 0,197 KLD y 91,4% top-1. La inestabilidad procede de la cuantización, no del motor.
- Las dos primeras filas de fidelidad son algo favorables porque las respuestas evaluadas las escribió el propio modelo cuantizado.
- No se ha ejecutado ningún benchmark estándar; no hay evidencia pública de rendimiento en tareas de sentido común, código o matemáticas.
- Dependencia total de los plugins modificados: la versión estándar de radiance-ktq no abre el archivo y otra versión de Radiance exige recompilar. El autor de los plugins originales no revisó los cambios; los fallos deben reportarse al repositorio de este modelo.
- Solo está probado en dos R9700 con ROCm y Docker; no hay validación en NVIDIA, en una sola tarjeta ni en otros backends.
- Licencia Tencent Hy 1.0 con términos comerciales adicionales para grandes negocios de Model-as-a-Service (Sección 10); no es una distribución oficial de Tencent.
- Riesgo de alucinación en contexto muy largo: a 150K la decodificación cae a 73 tokens/s y el tráfico PCIe de expertos aumenta, sin evaluación de degradación de la calidad en esa ventana.
- Idiomas soportados sin documentar.
- Repositorio de reciente creación (24 de diciembre de 2026), con 0 descargas y 0 likes: sin evidencia comunitaria de uso ni de estabilidad.
- Las tablas de n-gramas dependen del page cache y de un SSD rápido; un bloque dañado se rechaza, pero un almacenamiento lento degradará la latencia previsiblemente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dyluhn/Hy4.1-flash-KTQ-3.5bpw-radiance
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Perfil del autor: https://huggingface.co/Dyluhn
- Motor Radiance (referencia del autor): https://huggingface.co/StillDeadcode
- Plugins radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Repositorio del codec de tablas: https://huggingface.co/Dyluhn/Qwen4-35B-A3B-Lossless-Tables
- Parche de plugins: `source/hy41-flash-plugins.patch` dentro del repositorio
- Verificación de integridad: `SHA256SUMS` en el repositorio
- Licencia: `LICENSE` en el repositorio; avisos de plugins en `plugins/LICENSE`, `plugins/NOTICE` y `plugins/LICENSES/`
