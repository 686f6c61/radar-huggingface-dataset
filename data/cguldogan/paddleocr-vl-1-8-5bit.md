# cguldogan/PaddleOCR-VL-1.8-5bit

## Resumen

PaddleOCR-VL-1.8-5bit es una cuantizacion de 5 bits en formato MLX del modelo PaddleOCR-VL-1.8, un modelo vision-lenguaje de 0,9 mil millones de parametros especializado en el analisis de documentos. Lo desarrolla el equipo PaddlePaddle de Baidu, y esta version concreta la publica el usuario cguldogan como conversion para Apple silicon. El modelo resuelve tareas de extraccion estructurada de informacion a partir de imagenes de documentos: reconocimiento optico de caracteres, tablas, formulas, graficos, sellos y localizacion de texto (spotting).

La relevancia de esta ficha radica en que ofrece un OCR de documentos de ultima generacion ejecutable en hardware de consumo Apple (chips M-series) con un consumo de memoria de apenas 2 GB en pico. La cuantizacion de 5 bits reduce los pesos a 0,80 GB manteniendo una fidelidad alta frente a la referencia en float32: coincidencia exacta de tokens en 6 de 10 paginas de prueba y un error de caracteres del 2,7 %.

Arquitectonicamente hereda la estructura de las versiones 1.5 y 1.6 de PaddleOCR-VL, por lo que las versiones actuales de mlx-vlm lo cargan sin modificaciones. Es una opcion practica para pipelines de digitalizacion de documentos en local, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal, familia PaddleOCR-VL, backbone ERNIE4.5) |
| Parametros totales | 905.601.648 (0,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits afine, group size 64 (MLX); variantes bf16, 8, 6, 5 y 4 bits del mismo autor |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), custom_code |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje multimodal de 0,9 B de parametros que combina una torre de vision con un decodificador de lenguaje de la familia ERNIE4.5 (segun las etiquetas del repositorio). Esta version cuantiza tanto el decodificador como la torre de vision: los pesos se convierten con `mlx_vlm convert` a partir del `model.safetensors` original (sha256 `f81de9c1…21c66b61`). La cuantizacion es afine de 5 bits con group size 64, lo que deja los pesos en 0,80 GB frente a los 1,81 GB de la variante bf16.

El modelo base mantiene la misma arquitectura que PaddleOCR-VL 1.5 y 1.6, de modo que el codigo de inferencia de mlx-vlm lo carga directamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El tokenizador, la plantilla de chat y la configuracion del preprocesador son identicos a los del modelo original.

## Capacidades

- Reconocimiento optico de texto (OCR) plano a partir de imagenes de documentos, con el prompt `OCR:`.
- Reconocimiento de tablas con etiquetas OTSL, mediante el prompt `Table Recognition:`.
- Reconocimiento de formulas matematicas en formato LaTeX, con `Formula Recognition:`.
- Conversion de graficos a tablas de datos, con `Chart Recognition:`.
- Localizacion de texto (spotting): cada linea de texto seguida de ocho tokens `<|LOC_n|>` que codifican las cuatro esquinas del cuadrilatero normalizadas a 0-1000, con `Spotting:`.
- Reconocimiento de sellos, con `Seal Recognition:`.
- Capacidades multilingues limitadas a ingles, chino y multilingue segun las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision general, audio o modo thinking: no disponibles; el modelo esta especializado en analisis de documentos.

## Casos de uso

- Digitalizacion masiva de documentos escaneados: el modelo extrae texto plano de imagenes de paginas con el prompt `OCR:`, con un consumo de 2 GB de RAM en pico, lo que permite procesar lotes en un portatil Apple sin GPU dedicada.
- Extraccion de tablas a formato estructurado: usando `Table Recognition:` con etiquetas OTSL, se pueden convertir tablas de facturas, informes financieros o inventarios en datos parseables para su carga en bases de datos.
- Conversion de formulas cientificas a LaTeX: util para digitalizar articulos academicos o apuntes manuscritos, aunque conviene validar la salida porque las formulas presentan deriva respecto a la referencia en float32.
- Lectura de graficos de barras y lineas: `Chart Recognition:` genera una tabla con los valores estimados del grafico, util para informes periodisticos o de analisis, siempre que se acepte que los valores son estimaciones y no lecturas exactas.
- Localizacion de texto en imagenes (spotting): la salida con coordenadas normalizadas permite construir recortes, anotaciones o capas de busqueda sobre imagenes de documentos, con una deriva maxima de 1/1000 en las cajas.
- Verificacion de sellos en documentos oficiales: `Seal Recognition:` permite detectar y describir sellos en contratos, certificados o documentos notariales, integrable en flujos de validacion documental.
- Procesamiento local y privado de documentos sensibles: al ejecutarse enteramente en el dispositivo con mlx-vlm, evita enviar documentos confidenciales a servicios en la nube, lo que encaja en entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad de las cinco variantes de cuantizacion sobre las mismas 10 paginas de prueba (imagenes de test de PaddleOCR-VL y tres paginas renderizadas: un informe denso ingles/chino, una formula LaTeX y un sello). La referencia es el checkpoint original en transformers 5.25.0, PyTorch, float32 y decodificacion greedy. Las velocidades son medianas medidas en un Apple M4 Pro (64 GB) con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Tokens exactos vs fp32 | Error de caracteres | Deriva de cajas (max, /1000) | Tokens/s decodificacion | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5 % | 0 | 241 | 2,8 GB |
| 8bit | 9,618 | 1,09 GB | 9/10 | 0,5 % | 0 | 385 | 2,2 GB |
| 6bit | 7,916 | 0,90 GB | 7/10 | 1,3 % | 1 | 423 | 2,0 GB |
| 5bit | 7,065 | 0,80 GB | 6/10 | 2,7 % | 1 | 482 | 2,0 GB |
| 4bit | 6,214 | 0,70 GB | 5/10 | 4,7 % | 2 | 500 | 1,9 GB |

Notas del autor: MLX en float32 reproduce token a token la referencia PyTorch fp32 en las 10 paginas, por lo que las diferencias restantes provienen del redondeo de bf16 y de la cuantizacion. Los fallos de bf16 y 8bit se concentran en la pagina de grafico sin eje y, donde los valores de barras son estimaciones y el modelo cambia sus estimaciones a partir de 2019 (por ejemplo, beneficio de 2020 de 25 a 20). En OCR plano, tablas y sellos, la coincidencia es exacta desde bf16 hasta 5 bits; en 4 bits el texto de la pagina densa sigue siendo identico pero dos saltos de linea se convierten en saltos de parrafo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,0 GB en pico para la variante de 5 bits; 1,9 GB en 4 bits; 2,8 GB en bf16.
- Hardware de referencia: Apple M4 Pro con 64 GB de memoria unificada, con mlx 0.32.5 y mlx-vlm 0.8.2.
- GPU recomendadas: al ser formato MLX, esta pensado para chips Apple silicon (series M1 a M4). No es compatible directamente con CUDA; para GPU NVIDIA habria que usar el checkpoint original de PaddlePaddle en otro runtime.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon; el consumo de 2 GB deja margen incluso en modelos con 8 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python `load`/`generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 482 tokens/s de decodificacion en la variante de 5 bits sobre M4 Pro; 500 tokens/s en 4 bits; 241 tokens/s en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-5bit (este) | 0,9 B | no disponible | MLX safetensors 5 bits | Apache-2.0 | 482 tok/s, 2,0 GB RAM pico, error de caracteres 2,7 % |
| PaddleOCR-VL-1.8-8bit (mismo autor) | 0,9 B | no disponible | MLX safetensors 8 bits | Apache-2.0 | 385 tok/s, 2,2 GB RAM, error de caracteres 0,5 % |
| PaddleOCR-VL-1.8-bf16 (mismo autor) | 0,9 B | no disponible | MLX safetensors bf16 | Apache-2.0 | 241 tok/s, 2,8 GB RAM, error de caracteres 0,5 % |
| PaddlePaddle/PaddleOCR-VL-1.8 (original) | 0,9 B | no disponible | safetensors PyTorch | Apache-2.0 | Referencia fp32; requiere transformers y PyTorch, no optimizado para Apple silicon |

La eleccion entre variantes depende del equilibrio entre fidelidad y velocidad: 5 bits duplica aproximadamente la velocidad de bf16 a costa de un error de caracteres del 2,7 % y de perder la coincidencia exacta en tareas de graficos y formulas. Para OCR plano, tablas y sellos, 5 bits mantiene la fidelidad exacta en las pruebas del autor.

## Limitaciones y advertencias

- Las formulas y los valores de graficos presentan deriva respecto a la referencia en float32; el propio autor advierte que la tarea de graficos es sensible a la precision.
- Las cajas de spotting pueden desplazarse hasta 1/1000 en las coordenadas normalizadas.
- El modelo esta especializado en documentos; no es un modelo de proposito general y no se documentan capacidades de razonamiento, codigo o agentes.
- Idiomas soportados limitados a ingles, chino y multilingue segun las etiquetas; no se detalla la cobertura real del resto de idiomas.
- Riesgo de alucinacion en tareas de estimacion (valores de graficos sin eje y) y en la interpretacion de documentos de baja calidad.
- Las versiones de mlx-vlm anteriores a un fix concreto ignoran `max_pixels` para PaddleOCR-VL, lo que altera las cajas de spotting; hasta que el fix se publique en una release hay que instalar desde la rama `paddleocr-vl-1.8` del repositorio del autor.
- Licencia Apache-2.0, que permite uso comercial; conviene revisar el fichero `LICENSE` del repositorio y las condiciones del modelo base.
- Al ser una cuantizacion de la comunidad (no oficial de PaddlePaddle), no hay garantia de soporte ni de actualizaciones por parte del equipo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-5bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Pesos identicos en mlx-community: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-5bit
- Variante bf16 del mismo autor: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-bf16
- Variante 8 bits: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-8bit
- Variante 6 bits: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-6bit
- Variante 4 bits: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-4bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Fix de `max_pixels` para PaddleOCR-VL: https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama con el fix: https://github.com/cguldogan/mlx-vlm/tree/paddleocr-vl-1.8
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Assets sinteticos de test de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
