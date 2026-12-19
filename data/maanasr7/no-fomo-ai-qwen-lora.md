# MaanasR7/no-fomo-ai-qwen-lora

## Resumen

No-FOMO AI: Qwen3.5-2B LoRA adapter es un adaptador LoRA de bajo rango (PEFT) publicado por MaanasR7 que ajusta el modelo base `togethercomputer/Qwen3.5-2B` para una tarea muy acotada: clasificar la fase actual del ciclo de vida de una tendencia en redes sociales (Emerging, Trending, Peaking o Declining) y acompanar la etiqueta con una explicacion breve. Forma parte del proyecto No-FOMO AI, cuyo lema es "Don't chase trends. Catch them early.".

El adaptador no es un modelo autonomo: requiere cargar el base Qwen3.5-2B (2.000 millones de parametros, segun la nomenclatura del modelo base) y aplicar encima los pesos LoRA, que ocupan unos 85 MB. El repositorio completo pesa 0,1 GB en formato safetensors y se distribuye bajo la libreria `peft`.

Su relevancia es limitada pero ilustrativa: es un ejemplo de fine-tuning sintetico de extremo a extremo (generacion de dataset con "Invent a Dataset" de Adaption Labs, busqueda automatica de configuracion con AutoScientist) sobre un modelo pequeno, orientado a un caso de uso concreto de analisis de tendencias. No cuenta con evaluacion sobre datos reales de redes sociales ni con benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 del base model; modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` (solo capas de lenguaje, bloques de vision excluidos) |
| Parametros totales | No disponible para el adaptador; el base model es Qwen3.5-2B (2.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base model) |
| Idiomas soportados | Ingles (dataset de entrenamiento en ingles unicamente) |
| Licencia | Apache-2.0 para el adaptador; el base model tiene su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante supervised fine-tuning con LoRA sobre `togethercomputer/Qwen3.5-2B`, usando PEFT 0.15.1. La configuracion LoRA es rank 32, alpha 64 y dropout 0,05, aplicada a los modulos de proyeccion de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de las capas de lenguaje, excluyendo los bloques de vision del modelo base. El tamano del adaptador es de aproximadamente 85 MB.

El entrenamiento se realizo en la plataforma Adaption Labs AutoScientist, con busqueda automatica de configuracion. Los datos consisten en 1.000 ejemplos sinteticos de instrucciones generados con "Invent a Dataset" de Adaption Labs para el dominio Social (Instagram, YouTube, Reddit), ampliados posteriormente con filas adicionales del mismo dominio y de otros dominios mediante la expansion de dataset de la plataforma. Todos los datos son sinteticos y no contienen informacion personal. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Clasificacion de la fase del ciclo de vida de una tendencia en redes sociales en una de cuatro etiquetas: Emerging, Trending, Peaking o Declining.
- Generacion de una explicacion breve y concisa que acompana a la etiqueta de clasificacion.
- Interpretacion de prompts estructurados que describen una tendencia: plataforma, tema, engagement actual y previo, crecimiento, menciones y periodo de observacion.
- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento es solo en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; aunque el base model incluye bloques de vision, el adaptador excluye explicitamente esas capas.

## Casos de uso

- Analisis de tendencias en marketing: el modelo recibe una descripcion estructurada de una tendencia (plataforma, tema, engagement actual y previo, crecimiento, menciones) y devuelve la fase del ciclo de vida junto con una justificacion, lo que permite a equipos de marketing priorizar que tendencias abordar antes de que alcancen el pico.
- Monitorizacion de redes sociales en tiempo real: integrado en un pipeline que extrae metricas de Instagram, YouTube o Reddit, el adaptador clasifica cada tendencia detectada y genera una etiqueta accionable para paneles de control.
- Filtrado de contenidos para creadores: un creador puede consultar el estado de una tendencia antes de invertir tiempo en producir contenido, evitando tendencias en fase Declining.
- Prototipado de clasificadores de dominio social: sirve como base para experimentar con fine-tuning LoRA sobre modelos pequenos y comparar convenciones de etiquetado heuristico.
- Educacion y demostracion de PEFT: el adaptador es un ejemplo reproducible de fine-tuning sintetico con LoRA sobre un modelo de 2B, util como referencia en talleres o cursos de ajuste fino.
- Generacion de explicaciones para informes: la salida incluye una explicacion breve que puede volcarse directamente en informes automatizados de tendencias.
- Clasificacion auxiliar en herramientas de scikit-learn: el proyecto incluye un modelo companion basado en scikit-learn para el sitio web en vivo, y este adaptador puede usarse como alternativa basada en LLM para comparar enfoques.

## Benchmarks y rendimiento

El unico resultado disponible es la comparacion del propio plataforma de entrenamiento (Adaption Labs AutoScientist) frente al modelo base sin ajustar, sobre el dataset de entrenamiento:

| Modelo | Win rate (reportado por Adaption Labs AutoScientist) |
|---|---|
| Base Qwen3.5-2B | 41% |
| Este adaptador | 59% |

Esta metrica es una puntuacion de preferencia head-to-head calculada por la plataforma de entrenamiento; no es accuracy, precision ni recall, y no se ha medido la precision de clasificacion sobre un conjunto de validacion independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 2B, la VRAM depende del base model y de su cuantizacion. En FP16 el base de 2B requiere aproximadamente 4-5 GB de VRAM; en cuantizacion 4 bits puede bajar a unos 1,5-2 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del base model, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en FP16, y en GPUs con 4 GB o menos si se cuantiza el base model.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el base model; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| No-FOMO AI Qwen3.5-2B LoRA | Adaptador ~85 MB sobre base de 2B | No disponible | Win rate 59% frente al base (metrica de plataforma, no accuracy) | Apache-2.0 (adaptador); base con licencia propia | Hugging Face, 0 descargas, 0 likes |
| Qwen3.5-2B (base) | 2B | No disponible | Win rate 41% en la comparacion de la plataforma | Licencia propia del base model | Hugging Face |
| No-FOMO AI (scikit-learn companion) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros adaptadores LoRA de clasificacion de tendencias o con modelos de clasificacion de texto de tamano similar.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos, por lo que el modelo aprende las convenciones de etiquetado del generador y no la dinamica real de las redes sociales; la precision en el mundo real es desconocida.
- Las etiquetas de fase (Emerging, Trending, Peaking, Declining) son clasificaciones heuristicas, no ground truth.
- Entrenado con un dataset pequeno y unicamente en ingles.
- No esta destinado a decisiones con consecuencias financieras, legales o de seguridad.
- No predice viralidad futura; solo describe la posicion actual de una tendencia en su ciclo de vida.
- No se ha evaluado sobre datos reales de redes sociales ni sobre un conjunto de validacion independiente.
- El win rate del 59% es una metrica de preferencia de la plataforma de entrenamiento, no una medida de precision, recall o F1.
- La licencia del base model debe verificarse por separado antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MaanasR7/no-fomo-ai-qwen-lora
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Modelo companion (scikit-learn): https://huggingface.co/MaanasR7/no-fomo-ai
- Codigo y web del proyecto: https://github.com/maanasruchandani/no-fomo-ai
- Adaption Labs: https://adaptionlabs.ai
