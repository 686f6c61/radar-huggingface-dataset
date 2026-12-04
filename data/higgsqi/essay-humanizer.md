# HiggsQi/essay-humanizer

## Resumen

Essay Humanizer es una suite de adaptadores LoRA en tres niveles disenada para reescribir ensayos argumentativos en chino y eliminar los patrones estilisticos tipicos de los textos generados por LLM (muletillas, paralelismos rigidos, frases cortadas), preservando de forma literal todos los datos facticos: cifras, anos, unidades tecnicas, nombres propios y marcadores de cita academica. Lo desarrolla el usuario HiggsQi y se distribuye bajo licencia Apache 2.0.

La suite se apoya en tres checkpoints base de la familia Qwen: Qwen4-35B-A3B (variante MoE, tier "cloud flagship"), Qwen3.5-9B-Base y Qwen3.5-4B-Base (tiers locales para GPU de consumo). El entrenamiento sigue un pipeline de tres etapas (SFT, SFT con ancla dorada y ORPO) y, segun la model card, los tres modelos alcanzan un 100 % de clasificacion como texto humano y puntuaciones AIGC de entre 0,0171 y 0,0209 en un benchmark ciego de 20 ensayos no vistos.

El modelo es relevante para flujos editoriales y academicos en chino que necesitan reducir la huella detectable de texto asistido por IA sin alterar la integridad de los datos citados. El adaptador del tier superior pesa solo 27,54 MB porque solo ajusta las proyecciones de atencion y congela los expertos FFN del MoE. El repositorio ocupa 10,9 GB por incluir pesos GGUF listos para ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre checkpoints Qwen (el tier superior es MoE) |
| Parametros totales | 4.326.350.848 (pesos safetensors del adaptador y base 4B); el tier superior Qwen4-35B-A3B no declara recuento en la informacion disponible |
| Parametros activos | no disponible (el tier superior es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (9B), GGUF Q8_0 (4B), BF16 para el adaptador de 9B, LoRA en BF16 sobre base para el tier superior |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 (los pesos base heredan la licencia de los checkpoints Qwen correspondientes) |
| Formato de pesos | safetensors (adaptadores LoRA) y GGUF (modelos cuantizados listos para llama.cpp) |

## Arquitectura y entrenamiento

La suite no entrena modelos desde cero: son adaptadores LoRA (libreria PEFT) sobre tres checkpoints base de Qwen. En el tier superior (Qwen4-35B-A3B), el adaptador ajusta unicamente las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y congela los expertos FFN del bloque MoE, lo que reduce el adaptador a 27,54 MB y preserva el conocimiento general del modelo base. En los tiers locales (9B y 4B) los adaptadores pesan 232,82 MB y 169,91 MB respectivamente, entrenados en BF16 sin perdida.

El entrenamiento sigue un pipeline de tres etapas: SFT inicial, una segunda fase de SFT con ancla dorada (gold-anchor) y una fase final de ORPO (optimizacion por preferencia directa sin modelo de referencia). La model card indica que no se empleo entrenamiento adversarial dirigido a detectores, pese a lo cual los tres modelos logran clasificacion 100 % humana en el benchmark ciego. El prompt de entrenamiento es fijo (plantilla en chino con instruccion, texto original y marcador de salida) y se recomienda replicarlo exactamente en inferencia.

## Capacidades

- Reescritura estilistica de ensayos argumentativos en chino: transforma borradores rigidos generados por LLM en prosa idiomatica.
- Preservacion literal de datos facticos: cifras, anos, unidades de medida, nombres propios y marcadores de cita (100 % de retencion declarada en el benchmark).
- Reduccion de cliches de IA: hasta un -96,0 % de frases plantilla segun la model card.
- Generacion de texto conversacional en chino (tag `conversational` en Hugging Face).
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al chino (`language: zh`).

## Casos de uso

- Edicion de articulos de opinion: el modelo reescribe parrafos con estilo de plantilla y devuelve prosa mas natural conservando todas las cifras y citas, lo que permite al editor revisar solo el estilo.
- Preparacion de trabajos academicos en chino: util para pulir la redaccion de secciones argumentativas manteniendo intactos los marcadores de cita y los datos tecnicos, algo critico en revisiones formales.
- Redaccion de contenidos editoriales a escala: con el GGUF Q4_K_M de 9B (5,83 GB) se puede desplegar en un portatil con GPU de 8 GB y procesar lotes de borradores sin conexion.
- Reduccion de la huella detectable de IA en textos publicados: la suite logra puntuaciones AIGC de 0,0171-0,0209 en el benchmark ciego, util para autores que quieren evitar que sus textos se clasifiquen como generados por maquina.
- Normalizacion de estilo en equipos de redaccion: aplicar el mismo adaptador a todos los borradores homogeneiza el tono y elimina las muletillas repetidas entre autores.
- Prototipado rapido con llama.cpp: los GGUF incluidos permiten probar el flujo completo en local con `llama-cli` y los parametros de muestreo recomendados (temperatura 0,85-0,90, top_p 0,95, repetition_penalty 1,05-1,06).

## Benchmarks y rendimiento

Resultados declarados en la model card sobre un benchmark ciego de 20 ensayos no vistos:

| Tier | Veredicto de deteccion IA | Puntuacion AIGC (menor = mas humano) | Reduccion de cliches IA | Solapamiento 5-gramas | Retencion numeros / citas | Artefacto |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 100 % humano | 0,0171 | -96,0 % | 0,110 | 100 % / 100 % | LoRA 27,54 MB |
| Qwen3.5-9B-Base (BF16) | 100 % humano | 0,0192 | -96,0 % | 0,124 | 100 % / 100 % | GGUF Q4_K_M 5,83 GB + LoRA |
| Qwen3.5-4B-Base (Q8_0) | 100 % humano | 0,0209 | -96,0 % | 0,107 | 100 % / 100 % | GGUF Q8_0 4,61 GB + LoRA |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tier 4B (Q8_0, 4,61 GB): cabe en GPU de consumo con 8 GB de VRAM (RTX 4060, RTX 5060) segun la model card.
- Tier 9B (Q4_K_M, 5,83 GB): tambien cabe en 8 GB de VRAM con llama.cpp y `-ngl 99`.
- Tier 35B-A3B (MoE): requiere GPU de nube o alta VRAM; el adaptador es minimo (27,54 MB) pero el modelo base pesa decenas de GB en BF16. No se especifica la VRAM exacta.
- Despliegue local: llama.cpp (`llama-cli`) con los GGUF incluidos.
- Despliegue en nube/alta VRAM: `transformers` + `peft` con `device_map="auto"` y `torch.bfloat16`.
- No se declaran opciones para vLLM, TGI ni Ollama, ni cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Essay Humanizer (esta ficha) | 4B / 9B / 35B-A3B (adaptadores LoRA) | no disponible | Reescritura estilistica en chino con preservacion factica | Apache 2.0 | Hugging Face, GGUF + LoRA |
| Qwen3.5-4B-Base (base sin adaptador) | 4B | no disponible | Modelo generico de proposito general | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.5-9B-Base (base sin adaptador) | 9B | no disponible | Modelo generico de proposito general | Apache 2.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B (base sin adaptador) | MoE (activos no disponibles) | no disponible | Modelo generico MoE de proposito general | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de humanizacion en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado exclusivamente para chino; no se declara soporte para otros idiomas.
- La model card advierte de que se deben verificar los numeros tecnicos criticos, la terminologia de dominio y las citas antes de publicar.
- Los pesos base heredan la licencia y condiciones de uso de los checkpoints Qwen correspondientes; conviene revisarlas para uso comercial.
- El adaptador del tier superior congela los expertos FFN del MoE, por lo que su conocimiento factual depende integramente del modelo base.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El prompt de entrenamiento es fijo; desviarse de la plantilla puede degradar la calidad de la reescritura.
- El benchmark ciego consta de solo 20 ensayos, una muestra pequena que limita la generalizacion de los resultados declarados.
- El uso orientado a evadir detectores de IA puede entrar en conflicto con las politicas academicas o editoriales del usuario; la responsabilidad recae en quien lo despliega.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HiggsQi/essay-humanizer
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
