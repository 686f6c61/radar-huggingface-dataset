# AMAImediacom/Inkling-2-Mini-FP16-MLX-4bit

## Resumen

Inkling-2-Mini-FP16-MLX-4bit es una cuantizacion en 4 bits del modelo Inkling-2-Mini de thinkingmachines, empaquetada por AMAImediacom para su ejecucion en macOS sobre Apple Silicon mediante el framework MLX y Metal. Se trata de un modelo de la familia Inkling2Loop con arquitectura `Inkling2LoopForConditionalGeneration`, orientado a generacion condicional y tareas de traduccion o doblaje dentro de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform (framework DHCF-FNO).

El paquete conserva los pesos no cuantizados, escalas y sesgos en FP16 tal como los produjo la conversion original, y aplica cuantizacion afin de 4 bits con `group_size=16` sobre los pesos cuantizados, con descompresion en tiempo de ejecucion en MLX. El repositorio ocupa 17,3 GB repartidos en cuatro shards de safetensors. La ficha se publica sin datos verificados de parametros, contexto, licencia ni benchmarks, por lo que la evaluacion tecnica queda limitada a lo declarado en la model card.

La relevancia actual es acotada: se trata de un artefacto de cuantizacion local sin descargas ni likes registrados, cuya utilidad principal es permitir inferencia local en chips de la serie M de Apple sin disponer de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (familia Inkling2Loop); tipo de red no disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se debe inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=16 (MLX); pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del repositorio original thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | safetensors (4 shards), MLX; dtypes reales en cabeceras: BF16=24, F16=1148, F32=133, U32=250, U8=72 |

Datos adicionales del paquete: tamano de carpeta 16 GB, tamano de repo 17,3 GB, 17 archivos de nivel superior, `config.json` con dtype `float16` y cuantizacion 4-bit, libreria `mlx`, fecha de creacion 2026-12-22, release original 2026-11-17, fecha de release declarada por el empaquetador 2026-11-21.

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Inkling2LoopForConditionalGeneration` y la etiqueta `inkling2_loop`, lo que sugiere una variante con mecanismo de bucle o iteracion sobre capas, aunque no se detalla el tipo exacto de red (transformer, hibrida o SSM). No se proporciona informacion sobre numero de capas, dimensiones de atencion, cabezas, ni sobre el regimen de entrenamiento: no hay datos de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO o alguna fase de ajuste por preferencias.

La innovacion tecnica declarada es exclusivamente de empaquetado: cuantizacion 4-bit en MLX para Apple Silicon con descompresion en tiempo de ejecucion, manteniendo los tensores no cuantizados, escalas y sesgos en su precision original (FP16 en su mayoria, con presencia de BF16, F32, U32 y U8 en las cabeceras). El autor advierte explicitamente de que los tensores no son exclusivamente FP16 y que no se realizo ninguna conversion silenciosa de dtype. El modelo se enmarca en el framework DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators) de la plataforma NOESIS.

## Capacidades

- Generacion condicional de texto y traduccion, segun el tipo de arquitectura `ForConditionalGeneration` y el uso declarado en `mlx_lm` para modelos causales o de traduccion.
- Procesamiento de audio y voz, ya que la model card menciona `mlx_audio` y pipelines compatibles con MLX para modelos de habla y TTS.
- Doblaje multilingue automatizado, contexto de uso declarado dentro de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform.
- Ejecucion local en macOS Apple Silicon (M1 y posteriores) mediante MLX / Metal.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think), vision, matematicas avanzadas: no disponible en la informacion proporcionada.

## Casos de uso

- Doblaje automatizado de contenido audiovisual: el modelo se integra en la plataforma NOESIS para generar y sincronizar locuciones traducidas; su empaquetado MLX permite ejecutar el pipeline completo en un Mac sin depender de servicios en la nube.
- Traduccion local de subtitulos y guiones: con `mlx_lm` se puede cargar el modelo directamente y generar traducciones en un flujo por lotes sobre archivos de texto, manteniendo los datos en el equipo.
- Prototipado de TTS y pipelines de voz: mediante `mlx_audio` y el loader correspondiente, el modelo puede servir como base para experimentos de sintesis de voz en local antes de escalar a produccion.
- Investigacion de cuantizacion en Apple Silicon: el paquete documenta dtypes reales y estrategia de cuantizacion, por lo que es util como referencia reproducible para estudios comparativos de calidad 4-bit frente a FP16 en MLX.
- Evaluacion de modelos de traduccion condicional en entornos sin GPU: un equipo con M1 Max o superior puede ejecutar inferencia sin tarjeta grafica dedicada, util en laboratorios con presupuesto de hardware limitado.
- Integracion en aplicaciones de escritorio para macOS: el paquete no requiere GGUF ni una segunda copia del modelo, lo que simplifica el despliegue embebido en apps nativas que usen MLX como backend.
- Generacion de borradores de guion y adaptacion de dialogos: el modelo puede producir variantes de texto condicionadas a un contexto previo, aunque no se dispone de datos sobre ventana de contexto para dimensionar el caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, BLEU, WER ni de calidad de cuantizacion frente al modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 17,3 GB en disco y la carpeta del paquete 16 GB; como referencia orientativa, la inferencia en MLX con cuantizacion 4-bit suele requerir memoria unificada del orden del tamano de los pesos mas el overhead de activaciones, pero no se confirma en la informacion.
- GPU recomendadas: Apple Silicon de la serie M (M1 y posteriores), con M1 Max citado explicitamente por el autor como objetivo. No se mencionan A100, H100 ni RTX.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx_lm` (`mlx_lm.load` / `generate`) para modelos causales y de traduccion; `mlx_audio` o pipelines de audio compatibles con MLX para modelos de voz y TTS. No se requiere GGUF ni copia adicional del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificados de parametros, contexto ni rendimiento del modelo original Inkling-2-Mini ni de esta cuantizacion, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia estructural, la unica alternativa documentada en la informacion es el propio repositorio original `thinkingmachines/Inkling-2-Mini`, del que este paquete es una cuantizacion derivada:

| Modelo | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini (original) | no disponible | no disponible | Apache-2.0 | Hugging Face, thinkingmachines |
| Inkling-2-Mini-FP16-MLX-4bit | safetensors MLX | 4-bit, group_size=16 | Apache-2.0 | Hugging Face, AMAImediacom |

No se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion de calidad frente a FP16, aunque el autor afirma que preserva una calidad cercana al original; no se aportan mediciones que lo respalden.
- Los tensores no son exclusivamente FP16 (hay BF16, F32, U32 y U8), lo que puede complicar la portabilidad a runtimes distintos de MLX.
- El modelo esta empaquetado exclusivamente para macOS Apple Silicon y MLX; no es directamente utilizable en Linux, Windows o GPU NVIDIA sin reconversion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano efectivo ni requisitos de memoria.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad en produccion.
- La licencia Apache-2.0 se hereda del repositorio original; el autor remite al archivo `LICENSE` incluido. Conviene verificar los terminos antes de uso comercial.
- El repositorio no registra descargas ni likes, y el autor declara que el empaquetado se financia mediante donaciones; no hay evidencia de validacion externa.
- La model card incluye avisos sobre recursos de hardware del autor y enlaces de donacion que no deben interpretarse como informacion tecnica del modelo.
- El paquete incluye un archivo `.DS_Store`, residuo de macOS sin relevancia tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Inkling-2-Mini-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty: https://boosty.to/amaimediacom
- DonateX: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
