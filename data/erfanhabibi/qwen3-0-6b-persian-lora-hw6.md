# Erfanhabibi/Qwen3-0.6B-Persian-LoRA-HW6

## Resumen
Qwen3-0.6B-Persian-LoRA-HW6 es un adaptador LoRA de caracter educativo publicado por Erfanhabibi sobre el modelo base Qwen/Qwen3-0.6B, orientado al ajuste de instrucciones en persa (farsi) y con soporte secundario de ingles. No es un modelo autonomo: los pesos preentrenados no se incluyen y el resultado debe cargarse como adaptador PEFT sobre el Qwen3-0.6B original. El entrenamiento empleo un subconjunto filtrado de 2.500 conversaciones del dataset amiralifirouzi/Persian-SFT-102K durante una epoca en una Tesla T4.

Es relevante como demostracion reproducible y de bajo coste de fine-tuning con LoRA en un modelo de 0,6B de parametros, asi como para analizar los efectos del ajuste en modelos muy pequenos: la perdida de validacion bajo de 2,3124 a 1,5552, pero una revision ciega de seis prompts en persa mostro peor adherencia a instrucciones (3,00 a 2,33) y peor fluidez (3,17 a 2,17). El autor lo restringe a uso academico y advierte de repeticiones y errores factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador causal del modelo base Qwen3-0.6B con adaptadores LoRA (rango 8, alpha 16, dropout 0,05) en q_proj y v_proj |
| Parametros totales | Adaptador LoRA; numero exacto en el adaptador no disponible (modelo base: 0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (base cargada en FP16) |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (PEFT, libreria peft) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3-0.6B, un transformador causal de 0,6B de parametros. El ajuste LoRA se limita a las proyecciones q_proj y v_proj con rango 8, alpha 16 y dropout 0,05, manteniendo la base en FP16. Se uso un lote efectivo de 8, semilla 42 y una epoca sobre 2.500 conversaciones en persa filtradas de amiralifirouzi/Persian-SFT-102K, en una Tesla T4. La loss se calcula solo sobre la respuesta final y su token de parada. No se anadieron tokens al tokenizador.

La perdida de validacion sobre 128 ejemplos paso de 2,3124 a 1,5552. La evaluacion humana fue una unica revision ciega de seis prompts en persa, con menores puntuaciones de adherencia (3,00 a 2,33) y fluidez (3,17 a 2,17); dos comprobaciones en ingles obtuvieron 5 en adherencia. El autor recomienda usar la plantilla de chat de Qwen con la opcion enable_thinking desactivada, decodificacion greedy y un maximo de 160 tokens nuevos.

## Capacidades
- Generacion de texto e instrucciones en persa (fa) e ingles (en).
- Ajuste orientado a conversaciones multi-turno del dataset Persian-SFT-102K.
- Soporte de plantilla de chat de Qwen (etiquetas think disponibles en la base, desactivables con enable_thinking=False).
- Carga como adaptador PEFT sobre Qwen3-0.6B mediante peft.PeftModel.
- No se documentan funciones de tool calling, vision, audio ni razonamiento agente.

## Casos de uso
- Practica academica de fine-tuning con LoRA: reproduccion del entrenamiento en una T4 de Colab para estudiar costes, hiperparametros y efectos en modelos pequenos.
- Generacion condicionada en persa en demos educativas: respuestas a prompts cortos con la plantilla de chat de Qwen, modo greedy y limite de 160 tokens nuevos.
- Analisis de interferencia bilingue: comparacion de degradacion en persa frente a ingles usando las puntuaciones del archivo comparison_scores.csv.
- Estudio de calibracion de evaluadores: uso de la revision ciega de seis prompts como ejemplo de metodologia de evaluacion subjetiva en modelos pequenos.
- Prototipado local con GPU de consumo: inferencia del par base + adaptador en FP16 en tarjetas como T4 o superiores, sin endpoint de produccion.
- Base para nuevos experimentos de LoRA: el adaptador sirve como punto de partida para ajustar rangos, datos o proyecciones objetivo en otros idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdida de validacion (2,3124 a 1,5552 en 128 ejemplos) y puntuaciones cualitativas en seis prompts en persa, que no constituyen un benchmark general.

## Requisitos de hardware
- VRAM estimada: el modelo base de 0,6B en FP16 ocupa aproximadamente 1,2 GB de pesos, mas memoria de activaciones para contexto corto; no se publica el requisito exacto.
- GPU utilizada en entrenamiento: Tesla T4.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 (T4, RTX 3060 y superiores); no disponible una medicion especifica.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers + peft (flujo documentado); conversiones a vLLM, llama.cpp, Ollama o TGI no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Persian-LoRA-HW6 (este) | Adaptador LoRA sobre 0,6B | No disponible | Perdida de validacion 1,5552; revision humana con caida de adherencia y fluidez | No disponible | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA en persa sobre Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un adaptador educativo; no es un modelo autonomo y requiere Qwen/Qwen3-0.6B.
- La revision humana indica menor adherencia a instrucciones y menor fluidez en persa que la base; el autor espera repeticiones y errores factuales.
- La evaluacion se limita a seis prompts y 128 ejemplos de validacion; no hay benchmark general.
- Licencia del adaptador no disponible; el autor exige verificar los terminos del modelo base y de los datos antes de reutilizar.
- Uso restringido a coursework por decision del autor.
- Decodificacion recomendada greedy y limite de 160 tokens nuevos; con otros ajustes no hay garantia de calidad.
- El repositorio registra 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Erfanhabibi/Qwen3-0.6B-Persian-LoRA-HW6
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
