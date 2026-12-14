# abhiphull/Tradestie-Fin-7B-Trader

## Resumen

Tradestie-Fin-7B-Trader es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por Tradestie, orientado a la disciplina de ejecución en trading, el dimensionamiento de riesgo y la elaboración de análisis post-mortem de operaciones. A diferencia de los chatbots financieros genéricos, el modelo está entrenado específicamente para tareas de control de drawdown, evaluación de estructuras de opciones y gestión de tamaño de posición, con un enfoque declarado en la disciplina operativa más que en la predicción de precios.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct (7.615.616.512 parámetros) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Forma parte de una familia de ocho modelos financieros de Tradestie que cubren extracción JSON de informes SEC, valoración DCF, macro, estructura de mercado, orquestación y crítica cuantitativa y editorial.

Su relevancia radica en la especialización vertical: el autor declara un corpus de entrenamiento de 960 registros estrictamente anonimizados (800 de SFT y 160 de DPO), sin balances privados ni fórmulas propietarias. Es un modelo de nicho, con cero descargas y cero likes en el momento de la ficha, y sin benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer denso Qwen2.5-7B-Instruct, de 7.615.616.512 parámetros. La model card no detalla cambios arquitectónicos respecto al modelo base; se asume la misma arquitectura de atención estándar de Qwen2.5, sin innovaciones declaradas como decodificación especulativa o atención lineal.

El entrenamiento se realizó sobre un corpus declarado de 960 registros de trading y post-mortem estrictamente anonimizados: 800 ejemplos de SFT (supervised fine-tuning) y 160 de DPO (direct preference optimization). El autor afirma que el corpus no contiene balances privados ni fórmulas propietarias. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni la metodología de anonimización. El enfoque del ajuste está en la disciplina de ejecución consciente del régimen de mercado, el control de drawdown, la evaluación de estructuras de opciones y los análisis post-mortem estructurados de operaciones ganadoras y perdedoras.

## Capacidades

- Generación de texto conversacional en inglés, orientada a dominios financieros y de trading.
- Control de riesgo consciente del régimen de mercado: rechazo declarado de posiciones cortas en fases de capitulación (Phase-4 washouts), marcado de posiciones sobrecompradas extendidas en sectores fracturados y bloqueo de compras en caídas sobre breakdowns institucionales de alto volumen aislados.
- Dimensionamiento de posición: evaluación de riesgo normalizado en porcentaje, múltiplos R, solapamiento de exposición correlacionada y escalado de salidas hacia Call Gamma Walls.
- Disciplina en estructuras de opciones: evaluación de estructuras asimétricas sin capa, skew de estructura temporal de volatilidad implícita, arrastre theta por DTE en festivos y respuesta MTM en Day-1/Day-3.
- Análisis post-mortem estructurado de operaciones (win/loss).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada al inglés según los metadatos del Hub.

## Casos de uso

- Revisión de disciplina operativa: el modelo puede actuar como auditor de una operación concreta, evaluando si el tamaño de posición respeta el riesgo normalizado en porcentaje y los múltiplos R definidos por la estrategia del usuario, y señalando desviaciones.
- Control de riesgo previo a la ejecución: dado un contexto de régimen de mercado, el modelo puede marcar operaciones que su política declara no admisibles (por ejemplo, cortos en capitulación o compras en breakdowns aislados de alto volumen), sirviendo como capa de gating en un pipeline de señales.
- Evaluación de estructuras de opciones: para una estructura concreta (por ejemplo, mariposa o ratio spread), el modelo puede analizar el skew de la estructura temporal de IV, el arrastre theta según DTE y la asimetría sin capa, ayudando a descartar estructuras mal dimensionadas.
- Post-mortem automatizado de operaciones: integrado en un flujo de registro de trades, el modelo puede generar análisis estructurados de por qué una operación ganó o perdió, con foco en la ejecución y no solo en el resultado.
- Formación y simulación para traders: al ser Apache 2.0 y de 7B, puede desplegarse en local para entrenar a operadores en disciplina de sizing y evaluación de estructuras, sin exponer datos a servicios externos.
- Capa de crítica en un sistema multi-modelo: dentro de la familia Tradestie, puede actuar como el módulo de disciplina de ejecución que revisa las propuestas generadas por los modelos de estructura de mercado u orquestación antes de su aprobación final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 15,2 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 8 GB; en 4 bits, en torno a 4-5 GB (estimaciones estándar para un modelo denso de 7,6B; no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requiere conversión a GGUF, no publicada por el autor), así como transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Trader | 7,6B | No disponible | Disciplina de trading, riesgo y post-mortem | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct (base) | 7,6B | No disponible en esta ficha | Instrucción general y multilingüe | Apache 2.0 | Ampliamente disponible |
| Tradestie-Fin-7B-Valuation | 7B | No disponible | Valoración DCF y múltiplos | Apache 2.0 | Hugging Face (familia Tradestie) |
| Tradestie-Fin-8B-Instruct | 8B | No disponible | Estructura de mercado y gamma walls | Apache 2.0 | Hugging Face (familia Tradestie) |

La comparación con alternativas financieras de otros desarrolladores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento es muy reducido (960 registros), lo que limita la generalización y aumenta el riesgo de sobreajuste a los estilos concretos del dataset.
- Entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en datos financieros: el modelo no está diseñado para predecir precios ni para producir cifras de mercado fiables; sus salidas deben tratarse como asesoramiento de disciplina, no como datos verificados.
- Las políticas de gating declaradas (rechazo de cortos en capitulación, bloqueo de compras en breakdowns) son heurísticas aprendidas del corpus y pueden no ajustarse al marco de riesgo del usuario.
- No se declara soporte de tool calling ni de agentes; integrarlo en pipelines requiere orquestación externa.
- Sin benchmarks publicados ni validación independiente; cero descargas y cero likes en el Hub en el momento de la ficha, lo que implica ausencia de evidencia de uso en producción.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no constituye asesoramiento financiero regulado; su uso en decisiones de inversión reales requiere supervisión humana y cumplimiento normativo.
- El tamaño del repo (15,2 GB) incluye los pesos en safetensors; no se publican cuantizaciones oficiales, por lo que el despliegue en hardware limitado exige conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Trader
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLMs financieros open source y benchmarks: https://tradestie.com/tools/open-source-finance-llm/
- Notebook de inicio para estudiantes (Colab T4): https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON/blob/main/Tradestie_Open_Finance_LLM_Student_Starter.ipynb
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Modelos relacionados de la familia: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro, https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct, https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Quant-Critic, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Editorial-Critic, https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
