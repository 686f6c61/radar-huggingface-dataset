# arzaan789/lfm2.5-1.2b-instruct

## Resumen

LFM2.5 1.2B Instruct es un ajuste fino (fine-tune) de instrucciones derivado de LiquidAI/LFM2.5-1.2B-Base, publicado por el usuario arzaan789 en Hugging Face. Se trata de un modelo ligero de 1.170.340.608 parámetros (aproximadamente 1.170 M de pesos totales segun metadatos del Hub) orientado a generacion de texto conversacional y pensado para ejecutarse integramente en local. Su valor principal radica en ser un ajuste LoRA de rango 16 entrenado y fusionado sobre Apple Silicon (M2, 8 GB de memoria unificada), lo que lo convierte en un ejemplo reproducible de fine-tuning local de un modelo de ~1,2B.

El modelo se distribuye en safetensors (FP16, pesos fusionados) y en GGUF con cuantizacion Q4_K_M generada con llama.cpp, lo que facilita su despliegue en equipos consumer mediante Ollama o llama.cpp. La licencia es la LFM Open Licence v1.0 heredada del modelo base, no una licencia permisiva de tipo Apache o MIT.

Es relevante ahora como muestra del ecosistema de fine-tunes de modelos pequenos orientados a ejecucion local y Apple Silicon, si bien se trata de un experimento piloto con datos sinteticos y plantilla generada, sin resultados públicos de benchmarks ni garantias de calidad frente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la model card; tagged como lfm2) |
| Parametros totales | 1.170.340.608 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Safetensors FP16 (pesos fusionados) y GGUF Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open Licence v1.0 (lfm1.0, licencia "other") |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo en la informacion disponible; la model card no describe capas, atencion ni tipo de bloque (transformer, SSM o hibrido). Los tags apuntan a la familia lfm2 y el peso total ronda los 1,17B parametros.

El proceso de entrenamiento reportado es un LoRA SFT de rango 16 sobre un conjunto de datos de instrucciones pequeno, sintetico y generado con plantillas, entrenado en un Apple M2 con 8 GB de memoria unificada (dispositivo MPS) y fusionado de vuelta en los pesos del modelo base y guardado en FP16. El autor declara explicitamente que se trata de un fine-tune piloto, no una version optimizada para benchmarks, y no realiza ninguna afirmacion sobre rendimiento. No se indican numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Ejecucion local en equipos con Apple Silicon (tag apple-silicon) y en general en CPU/GPU via llama.cpp y Ollama.
- Uso como modelo de instrucciones basado en el base LFM2.5-1.2B.
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas y codigo: no disponibles o no documentadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales locales: el modelo, al estar en GGUF Q4_K_M y tener ~1,17B parametros, puede desplegarse en un portatil o Mac con poca memoria para probar flujos de chat sin nube.
- Experimentacion educativa con fine-tuning LoRA: sirve como referencia reproducible de un LoRA SFT fusionado en pesos FP16 entrenado en Apple Silicon.
- Eleccion de modelo base para nuevos fine-tunes ligeros: al partir de LFM2.5-1.2B y distribuirse en GGUF, integra bien en pipelines de cuantizacion con llama.cpp.
- Inferencia offline en dispositivos con recursos limitados: su tamano reducido permite ejecutarlo en CPU con llama.cpp o via Ollama (`ollama run hf.co/arzaan789/lfm2.5-1.2b-instruct`).
- Pruebas comparativas de cuantizacion Q4_K_M frente a FP16: el repo incluye ambas versiones para medir impacto de la cuantizacion en tamano y latencia.
- Base para aplicaciones de generacion de texto simple (resumen, reescritura, respuestas cortas) en entornos sin conectividad, siempre con validacion humana por tratarse de un fine-tune piloto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no realiza afirmaciones de rendimiento y que se trata de un fine-tune piloto sobre datos sinteticos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3-2,4 GB en FP16 para los ~1,17B parametros; alrededor de 0,7-1 GB para la version GGUF Q4_K_M (mas overhead de contexto).
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con >=2-3 GB de VRAM puede ejecutar FP16; la version cuantizada permite incluso ejecucion en CPU.
- Uso en GPU consumer: cabe sin dificultad en GPUs consumer de 4 GB o mas (por ejemplo, RTX 3050/4060 en versiones cuantizadas) y es apto para Apple Silicon con 8 GB de memoria unificada (el propio autor lo entreno en un M2 de 8 GB).
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/lfm2.5-1.2b-instruct`), llama.cpp (`./llama-cli -m model-q4_k_m.gguf -n 128 -p "Hello"`). Otras opciones (vLLM, TGI) no se mencionan, aunque podrian aplicarse a la version safetensors si la arquitectura es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arzaan789/lfm2.5-1.2b-instruct | ~1,17B | No disponible | Sin benchmarks publicados (fine-tune piloto) | LFM Open Licence v1.0 | HF (safetensors + GGUF) |
| LiquidAI/LFM2.5-1.2B-Base (modelo base) | ~1,17B | No disponible en la informacion | No disponible en la informacion | LFM Open Licence v1.0 | HF |
| Otros modelos ligeros de ~1-2B | No disponible | No disponible | No disponible | Variable | Variable |

Solo se dispone como referencia inequivoca del modelo base LiquidAI/LFM2.5-1.2B-Base del que deriva; no hay datos comparativos de contexto, rendimiento o licencia de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un fine-tune piloto: el autor advierte que los datos de entrenamiento son pequenos, sinteticos y generados con plantillas, sin ajuste orientado a benchmarks.
- Riesgo de alucinacion: al desconocerse la composicion de datos y al no haber evaluaciones, la fiabilidad factica no esta garantizada.
- Sesgos: no documentados; el dataset sintetico y de plantilla puede amplificar sesgos del modelo base o introducir artefactos de plantilla.
- Contexto y soporte idiomatico: longitud de contexto e idiomas no disponibles; no se recomienda asumir cobertura multilingue.
- Licencia: LFM Open Licence v1.0 (licencia "other"), no permisiva; el uso comercial requiere revisar los terminos en el repositorio del modelo base.
- Uso en produccion: no apto como modelo de produccion sin evaluacion previa propia; no hay garantias de calidad ni de seguridad.
- Discrepancia entre el nombre del repo (lfm2.5) y el tag de licencia lfm1.0: conviene verificar la licencia aplicable en el repo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arzaan789/lfm2.5-1.2b-instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Ejecucion con Ollama: `ollama run hf.co/arzaan789/lfm2.5-1.2b-instruct`
- Ejecucion con llama.cpp: `./llama-cli -m model-q4_k_m.gguf -n 128 -p "Hello"`
