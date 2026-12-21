# CVLUESTC/SP-AR

## Resumen

SP-AR (Spatial-Pyramid Autoregressive) es un modelo de generacion de imagenes clase-condicional desarrollado por el grupo CVL-UESTC (Jinhua Zhang, Leheng Zhang, Wei Long, Zihong Zhang, Xinchun Ji, Xun Jiang y Shuhang Gu). Genera una imagen a partir de un identificador de clase de ImageNet-1K, combinando un encoder con cuantizador vectorial, un decoder y un generador autorregresivo entrenado sobre representaciones visuales en piramide espacial.

El modelo aborda el coste computacional de la generacion autorregresiva de imagenes: en lugar de predecir todos los tokens de forma secuencial, muestrea 16 tokens globales uno a uno y despues predice en paralelo todos los tokens de cada nivel mas fino de la piramide. Esto reduce el numero de rondas de muestreo a 19 en 256 x 256 y 20 en 512 x 512, con 240 tokens para las variantes 256 y 496 tokens para la variante 512.

Se publican tres checkpoints (SP-AR-B-256, SP-AR-L-256 y SP-AR-B-512) con pesos EMA en formato safetensors. Es relevante como referencia reproducible para investigacion en generacion autorregresiva eficiente, con resultados de FID e Inception Score reportados en ImageNet y codigo de entrenamiento y evaluacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador autorregresivo sobre representaciones visuales en piramide espacial, con encoder, cuantizador vectorial y decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; 240 tokens (variantes 256) y 496 tokens (variante 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin versiones cuantizadas) |
| Idiomas soportados | no aplica (generacion de imagenes) |
| Licencia | Codigo Apache 2.0 salvo indicacion en contrario; licencia de los pesos no disponible |
| Formato de pesos | safetensors (encoder_ema, decoder_ema, generator_ema) |

## Arquitectura y entrenamiento

SP-AR es un modelo de generacion de imagenes clase-condicional de tipo autorregresivo sobre tokens visuales. El pipeline consta de tres componentes: un encoder con cuantizador vectorial que transforma la imagen en una representacion discreta en piramide espacial, un decoder que reconstruye la imagen a partir de los tokens, y un generador autorregresivo que produce los tokens condicionado por el ID de clase de ImageNet. La innovacion principal es el esquema de muestreo jerarquico: primero se generan 16 tokens globales de forma secuencial y, a continuacion, todos los tokens de cada nivel mas fino se predicen en paralelo, lo que reduce las rondas de muestreo a 19 (256 x 256) y 20 (512 x 512).

El entrenamiento se realiza sobre ILSVRC/imagenet-1k. La model card menciona una etapa de ajuste denominada FDPT aplicada al generador autorregresivo, pero no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. Se publican pesos EMA para los tres componentes y recursos de entrenamiento y evaluacion (incluido el backbone VGG16 para LPIPS, descargado aparte desde PyTorch).

## Capacidades

- Generacion de imagenes clase-condicional a partir de un ID de clase de ImageNet-1K.
- Generacion a 256 x 256 (SP-AR-B-256 y SP-AR-L-256) y 512 x 512 (SP-AR-B-512).
- Muestreo jerarquico con prediccion paralela por nivel de la piramide espacial.
- Soporte de classifier-free guidance (CFG) con escalas recomendadas de 1.5 (256) y 1.6 (512).
- Reconstruccion de imagenes desde tokens mediante el decoder.
- Generacion de rejillas de muestras multiples por clase (demo con 16 imagenes).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de vision, audio ni thinking mode.

## Casos de uso

- Investigacion en generacion autorregresiva de imagenes: el modelo sirve como baseline reproducible con codigo de entrenamiento y evaluacion, permitiendo comparar esquemas de muestreo jerarquico frente a difusion o autoregresivos secuenciales.
- Evaluacion de metodos de cuantizacion visual: al separar encoder, cuantizador y decoder en ficheros independientes, se puede sustituir o analizar cada componente y medir rFID de reconstruccion.
- Generacion controlada por clase para estudios de diversidad: con el ID de clase y CFG ajustable se pueden generar lotes de 16 imagenes por clase para analizar cobertura de modos y colapso.
- Benchmarking de eficiencia de muestreo: las 19-20 rondas de muestreo permiten medir latencia y throughput en GPU y comparar con generadores secuenciales de cientos de pasos.
- Docencia y formacion: el pipeline completo (encoder, cuantizador, decoder, generador) con instrucciones de instalacion y scripts de generacion es adecuado para explicar generacion autoregresiva de imagenes en cursos de vision por computador.
- Reconstruccion y analisis de representaciones: el decoder permite reconstruir imagenes de validacion de ImageNet-1K y estudiar la fidelidad de la representacion en piramide espacial.
- Generacion de datos sinteticos etiquetados para experimentos controlados: las imagenes generadas por clase pueden usarse en estudios de aumento de datos o evaluacion de clasificadores, siempre que la licencia de los pesos lo permita.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre ImageNet (rFID de reconstruccion, gFID e Inception Score con y sin CFG; menor FID y mayor IS son mejores):

| Checkpoint | Tokens | rFID | gFID / IS sin CFG | gFID / IS con CFG | Escala CFG |
|---|---:|---:|---:|---:|---:|
| SP-AR-B-256 | 240 | 1.58 | 2.78 / 178.2 | 1.59 / 254.4 | 1.5 |
| SP-AR-L-256 | 240 | 1.34 | 1.96 / 232.9 | 1.21 / 283.1 | 1.5 |
| SP-AR-B-512 | 496 | 2.46 | 3.10 / 165.9 | 1.71 / 258.2 | 1.6 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 8.0 GB en total (tres checkpoints con tres ficheros EMA cada uno mas recursos); cada checkpoint individual es sustancialmente menor, pero no se detalla el tamano por fichero.
- GPU recomendadas: la model card indica que la demo necesita una GPU CUDA; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del checkpoint cargado y del backend.
- Opciones de despliegue: scripts propios del repositorio de codigo (runs/ar_gen.sh) con configuraciones YAML por experimento; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce el numero de rondas de muestreo (19 en 256 x 256 y 20 en 512 x 512), pero no tiempos medidos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de generacion autorregresiva clase-condicional en ImageNet (parametros, contexto, rendimiento, licencia y disponibilidad). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo solo genera imagenes condicionadas por clases de ImageNet-1K; no acepta prompts de texto ni otras condiciones.
- No se detalla la licencia de los pesos: el codigo es Apache 2.0 salvo indicacion en contrario, pero el uso comercial de los checkpoints no esta confirmado y requiere revisar THIRD_PARTY_NOTICES.md y resources/SOURCES.md.
- Los recursos de evaluacion incluyen el backbone VGG16 de PyTorch descargado aparte, con su propia licencia.
- La evaluacion de reconstruccion requiere las imagenes de validacion de ImageNet-1K, sujetas a los terminos de uso del dataset.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni comportamiento fuera de la distribucion de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- No se publican datos de parametros totales, cuantizacion ni requisitos de VRAM, lo que dificulta planificar el despliegue en produccion.
- La generacion con CFG requiere ajustar la escala (1.5 en 256, 1.6 en 512); valores distintos pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/CVLUESTC/SP-AR
- Paper (arXiv): https://arxiv.org/abs/2612.30465
- OpenReview: https://openreview.net/forum?id=o6IsUtKlgQ
- Project page: https://nuanbaobao.github.io/SP-AR/
- Codigo y entrenamiento: https://github.com/CVL-UESTC/SP-AR
- Licencia del codigo: https://github.com/CVL-UESTC/SP-AR/blob/main/LICENSE
- Avisos de terceros: https://github.com/CVL-UESTC/SP-AR/blob/main/THIRD_PARTY_NOTICES.md
- Fuentes y licencias de recursos: https://huggingface.co/CVLUESTC/SP-AR/blob/main/resources/SOURCES.md
- Checkpoints SP-AR-B-256: https://huggingface.co/CVLUESTC/SP-AR/tree/main/checkpoints/SPAR-B-256
- Checkpoints SP-AR-L-256: https://huggingface.co/CVLUESTC/SP-AR/tree/main/checkpoints/SPAR-L-256
- Checkpoints SP-AR-B-512: https://huggingface.co/CVLUESTC/SP-AR/tree/main/checkpoints/SPAR-B-512
