# afnchi/bart-klasifikasi-diskriminasi

## Resumen

`afnchi/bart-klasifikasi-diskriminasi` es un modelo de clasificación de texto basado en la arquitectura BART, publicado en Hugging Face por el usuario afnchi. Por el nombre del repositorio ("klasifikasi diskriminasi", indonesio para "clasificación de discriminación"), el modelo parece estar orientado a detectar o categorizar contenido discriminatorio en texto, aunque la model card no lo confirma de forma explícita.

El checkpoint cuenta con 140.012.546 parámetros en pesos completos y un tamaño de repositorio de 0,6 GB, lo que corresponde a la configuración estándar de BART-base (aproximadamente 139 millones de parámetros en el encoder y decoder). Se distribuye en formato safetensors y es compatible con la librería `transformers` y con endpoints de inferencia del Hub.

La relevancia de este modelo es limitada: se trata de un fine-tuning de un modelo encoder-decoder clásico (BART, publicado originalmente en 2019) para una tarea concreta de moderación de contenido. La model card está generada automáticamente y no aporta información sobre datos de entrenamiento, métricas ni licencia, por lo que su uso en producción requeriría una validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, seq2seq) |
| Parametros totales | 140.012.546 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BART-base usa típicamente 1024 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre del repositorio sugiere indonesio, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en BART, un transformer encoder-decoder con atención bidireccional en el encoder y autoregresiva en el decoder, preentrenado originalmente mediante denoising (corrupción y reconstrucción de texto). El número de parámetros (140 millones) coincide con BART-base, que en su versión original se entrenó con 160 GB de texto en inglés.

No hay información disponible sobre el proceso de fine-tuning: ni el dataset utilizado, ni el número de épocas, ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se documenta si el modelo fue inicializado desde `facebook/bart-base` o desde otro checkpoint. La model card no menciona innovaciones técnicas ni detalles de entrenamiento.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que el modelo devuelve etiquetas y puntuaciones de confianza para un texto de entrada.
- Detección de contenido discriminatorio: por el nombre del repositorio, se espera que clasifique textos según si contienen o no discriminación, aunque las etiquetas concretas no están documentadas.
- No se ha confirmado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha confirmado capacidad multilingüe; el nombre sugiere indonesio pero no hay evidencia en la ficha.
- No se ha confirmado modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Moderación de comentarios en plataformas digitales: el modelo puede integrarse en un pipeline de premoderación para marcar comentarios potencialmente discriminatorios antes de la revisión humana, reduciendo la carga de los moderadores.
- Filtrado de contenido en foros y redes sociales: dado su tamaño (140 millones de parámetros), puede ejecutarse en CPU o en GPU de gama baja para clasificar grandes volúmenes de publicaciones en tiempo casi real.
- Análisis de discurso de odio en investigación sociológica: investigadores pueden usar el modelo para etiquetar corpus de texto y estudiar la prevalencia de lenguaje discriminatorio en muestras grandes.
- Detección de sesgos en atención al cliente: en un chatbot o sistema de tickets, el modelo puede señalar mensajes de usuarios que contengan lenguaje discriminatorio para activar protocolos de escalado.
- Enriquecimiento de datasets para entrenamiento: el modelo puede servir como etiquetador automático para construir conjuntos de datos de moderación que luego se revisen manualmente.
- Monitorización de canales de comunicación interna: en entornos corporativos, puede aplicarse a chats o correos para detectar incidentes de acoso o discriminación, siempre con las salvaguardas legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 560 MB para los pesos (140 millones de parámetros × 4 bytes), más overhead de activaciones; en fp16, alrededor de 280 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs consumer como GTX 1050, RTX 3050, RTX 4090, así como en A100 o H100 sin aprovechar su capacidad.
- Cabe en CPU: sí, con latencias de decenas a cientos de milisegundos por muestra según el hardware.
- Opciones de despliegue: `transformers` (pipeline de text-classification), TorchServe, ONNX Runtime, y potencialmente `llama.cpp` no aplica porque no es un modelo GGUF. vLLM y TGI no están optimizados para BART de clasificación, aunque podrían servir el modelo con limitaciones.
- Latencia y throughput estimados: no disponibles; para un modelo de 140 millones de parámetros en GPU consumer se esperan throughputs de cientos a miles de muestras por segundo en batch, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afnchi/bart-klasifikasi-diskriminasi | 140 M | no disponible | Clasificacion de texto | no disponible | Hugging Face |
| facebook/bart-base | 139 M | 1024 tokens | Generacion y clasificacion (base) | MIT | Hugging Face |
| distilbert-base-multilingual-cased | 135 M | 512 tokens | Clasificacion y embeddings | Apache 2.0 | Hugging Face |
| indobert-base-p1 | 124 M | 512 tokens | Clasificacion en indonesio | MIT | Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento del modelo de afnchi, y las alternativas se eligen por tamaño y posible dominio lingüístico. `indobert-base-p1` es una alternativa más ligera y específica para indonesio si el objetivo es clasificación en ese idioma.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un fine-tuning sobre BART-base (entrenado principalmente en inglés), es probable que herede sesgos del corpus original, pero no hay documentación.
- Riesgo de alucinación: relevante solo si se usa el decoder para generación; en clasificación el riesgo es de falsos positivos y falsos negativos, no de alucinación.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de entrada ni los idiomas soportados; el nombre sugiere indonesio pero no hay confirmación.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido. Esto es un bloqueo importante para producción.
- Caveats para producción: la model card está generada automáticamente y no aporta información sobre métricas, dataset ni etiquetas; el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. No se recomienda su uso en producción sin una evaluación propia y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/afnchi/bart-klasifikasi-diskriminasi
- Paper de BART (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact#compute
