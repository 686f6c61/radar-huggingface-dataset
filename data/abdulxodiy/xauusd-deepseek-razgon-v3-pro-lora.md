# Abdulxodiy/xauusd-deepseek-razgon-v3-pro-lora

## Resumen

XAUUSD-DeepSeek-Razgon-V3-PRO es un adaptador LoRA entrenado con QLoRA sobre el modelo base `unsloth/DeepSeek-R1-Distill-Qwen-7B-unsloth-bnb-4bit`, publicado por el usuario Abdulxodiy en Hugging Face. Su proposito es generar decisiones de trading estructuradas en JSON para el par XAUUSD (oro frente al dolar estadounidense), aplicando un sistema de filtros inspirado en Smart Money Concepts (SMC) e ICT, con enfasis en scalping y cuentas de fondeo ("razgon" en uzbeko).

El adaptador se entrena con rango 32 y alpha 64 sobre un conjunto de 2.291 ejemplos de entrenamiento y 255 de validacion cronologica (split 90/10 sin fuga de datos). La model card reporta una perdida de validacion de 0,2537, una precision de formato JSON del 100 % y una tasa de error de falsas entradas del 0 % sobre trampas hard-negative, aunque la precision exacta de accion es del 60 %.

Es relevante como ejemplo de fine-tuning de un modelo de razonamiento (destilado de DeepSeek-R1) hacia un dominio muy vertical, mostrando el patron de adaptar un LLM de 7B con QLoRA para producir senales de trading auditables en formato estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | No disponible (adaptador LoRA r=32, lora_alpha=64; modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | QLoRA en entrenamiento (base en 4 bits); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado mediante QLoRA sobre `DeepSeek-R1-Distill-Qwen-7B-unsloth-bnb-4bit`, una version cuantizada en 4 bits del destilado de DeepSeek-R1 sobre Qwen-7B. El entrenamiento se realizo con la libreria Unsloth y se publica como modulo PEFT independiente, por lo que requiere cargar el modelo base y aplicar el adaptador.

Los datos de entrenamiento consisten en 2.291 ejemplos de entrenamiento y 255 de validacion con split cronologico 90/10, lo que evita fuga temporal de datos. Se entreno durante 1,0 epoca (checkpoint-287) con perdida de entrenamiento de 0,2633 y perdida de validacion out-of-sample de 0,2537. El objetivo de salida es un JSON estructurado que codifica la decision de trading. La model card describe un sistema de 10 filtros ("10-Filtr Elite") que combina intermarket (DXY, US10Y, VIX), divergencia SMT entre XAUUSD y XAGUSD, ventanas ICT Silver Bullet, niveles PDH/PDL y barrido asiatico, divergencia RSI en M5, Bandas de Bollinger (20, 2.0), confluencia de Order Block y FVG, bloqueo por calendario economico de alto impacto en USD, gestion dinamica de balance con cooldown anti-revancha y salidas escalonadas (Bezubitok+, Runner Trailing, DEFENSIVE_EARLY_EXIT).

## Capacidades

- Generacion de decisiones de trading en formato JSON estructurado para XAUUSD.
- Razonamiento paso a paso heredado del modelo base DeepSeek-R1-Distill-Qwen-7B (etiquetas think).
- Aplicacion de reglas de analisis tecnico SMC/ICT: Order Blocks, FVG, barridos de liquidez, divergencias.
- Evaluacion de contexto intermarket (DXY, US10Y, VIX) y correlacion con XAGUSD.
- Gestion de riesgo integrada: cooldown anti-revancha tras dos stops, trailing de beneficios y salidas defensivas.
- Filtrado por sesiones de mercado (London Killzone, solapamiento NY) y eventos de calendario economico.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente, via cadena de pensamiento del modelo base; no hay integracion de agentes documentada.
- Capacidades multilingues: no disponibles (la model card esta en uzbeko e ingles).

## Casos de uso

- Generacion de senales de scalping en XAUUSD: el adaptador recibe un contexto de mercado (precios, indicadores, niveles) y devuelve una decision JSON con accion, entrada, stop y objetivos; es adecuado porque el entrenamiento fuerza salida estructurada con 100 % de precision de formato.
- Backtesting y evaluacion de estrategias: al producir decisiones deterministas en JSON, las salidas se pueden registrar y comparar contra resultados historicos sin post-procesado complejo.
- Filtro de falsas entradas en sistemas automatizados: la model card reporta 0 % de tasa de error en trampas hard-negative, lo que lo hace util como capa de veto sobre senales generadas por reglas clasicas.
- Asistente de analisis para traders discrecionales: el modelo puede explicar la confluencia de filtros (SMT, Order Block, divergencia RSI) antes de emitir la decision, aprovechando la cadena de razonamiento del modelo base.
- Integracion en bots de trading con gestion de riesgo: el cooldown anti-revancha y el trailing de beneficios estan codificados en el comportamiento entrenado, reduciendo la necesidad de logica externa.
- Investigacion de fine-tuning vertical: sirve como referencia metodologica para adaptar un LLM de razonamiento de 7B a un dominio financiero con QLoRA y validacion cronologica sin fuga de datos.
- Prototipado de pipelines de decision con salida JSON: util en entornos donde se necesita una interfaz estructurada entre el LLM y un motor de ejecucion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Train Loss | 0,2633 |
| Validation Loss (out-of-sample) | 0,2537 |
| JSON Format Accuracy | 100,0 % |
| Exact Action Accuracy | 60,0 % |
| False-Entry Error Rate (hard-negative traps) | 0,0 % |
| Epocas | 1,0 (checkpoint-287) |
| Tamano de split | 2.291 train / 255 validacion cronologica (90/10) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB; el modelo base de 7B en 4 bits requiere aproximadamente 5-6 GB de VRAM, y en fp16 alrededor de 14-16 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para el modelo base en precision completa; cualquier GPU con 8 GB o mas para la version cuantizada en 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4 bits (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM, llama.cpp (requiere fusionar el adaptador con el base y convertir a GGUF), Ollama (via fusion y cuantizacion), TGI; tambien carga directa con PEFT y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XAUUSD-DeepSeek-Razgon-V3-PRO (este) | LoRA r=32 sobre 7B | No disponible | Exact Action 60 %, JSON 100 % | Apache 2.0 | Hugging Face, 30 descargas |
| DeepSeek-R1-Distill-Qwen-7B (base) | 7B | No disponible | Benchmarks publicados por DeepSeek | MIT/Apache (segun variante) | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128K | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128K | Benchmarks publicados por Meta | Llama 3.1 Community | Hugging Face |

La comparativa con modelos de proposito general no es directa: este adaptador esta especializado en un unico instrumento y tarea, por lo que su rendimiento en benchmarks generales no se ha medido. Frente al modelo base, la ventaja es la salida JSON estructurada y las reglas de dominio; la desventaja es la perdida de generalidad.

## Limitaciones y advertencias

- Precision exacta de accion del 60 %: dos de cada cinco decisiones no coinciden con la etiqueta de referencia, lo que es insuficiente para uso autonomo en produccion sin validacion adicional.
- El benchmark es interno y de un unico autor; no ha sido replicado ni auditado externamente.
- Sesgos conocidos: no disponibles; el entrenamiento con 2.291 ejemplos puede sobreajustar a regimenes de mercado concretos del periodo cubierto.
- Riesgo de alucinacion: el modelo puede inventar niveles o indicadores si el contexto de entrada es incompleto; la salida JSON no garantiza coherencia con datos reales de mercado.
- Limitaciones de contexto o idioma: no especificadas; la model card esta en uzbeko, lo que puede afectar la documentacion y el soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del adaptador por separado.
- Caveat para produccion: es un adaptador PEFT, no un modelo autonomo; requiere cargar el base `unsloth/DeepSeek-R1-Distill-Qwen-7B-unsloth-bnb-4bit` y aplicar el adaptador. No se documenta el pipeline de inferencia ni el formato exacto de entrada esperado.
- Advertencia financiera: el uso de este modelo para operar en mercados reales conlleva riesgo de perdida de capital; no es asesoramiento financiero y debe acompanarse de gestion de riesgo y pruebas en demo.

## Enlaces

- Hugging Face: https://huggingface.co/Abdulxodiy/xauusd-deepseek-razgon-v3-pro-lora
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-7B-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria PEFT: https://github.com/huggingface/peft
