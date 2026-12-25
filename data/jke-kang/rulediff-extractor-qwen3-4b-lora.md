# jke-kang/rulediff-extractor-qwen3-4b-lora

## Resumen

RuleDiff Single-Sentence Rule Extractor (`v1-synth`) es un adaptador LoRA PEFT que ajusta el modelo base Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`) para extraer condiciones de reglas atomicas y literalmente ancladas a partir de una unica frase o pasaje corto en ingles, analizado de forma aislada. Lo desarrolla el usuario jke-kang como componente del sistema RuleDiff, una herramienta de revision que compara un aviso legal original con su reescritura en lenguaje claro.

El problema que resuelve es concreto: en el modo Check de RuleDiff, un modelo base propone casos limite numericos (por ejemplo, "una persona de 18 anos cumple en el original pero no en la reescritura"). Este adaptador lee cada frase citada de forma independiente, sin ver el otro borrador ni el veredicto del proponente, y la convierte en una regla JSON tipada (`numeric_bound`, `modality` o `exception`) con citas verbatim exactas, unidades canonicas y polaridad de elegibilidad, de modo que el verificador de aritmetica racional de RuleDiff pueda comprobar si ambas condiciones discrepan realmente en ese valor.

Es relevante porque demuestra un patron de verificacion neuro-simbolica con un adaptador de apenas 0,1 GB entrenado en unos 55 minutos sobre una RTX 4070 Ti de 12 GB, con datos 100 % sinteticos y cero solapamiento con los benchmarks de evaluacion (sin pasajes de eCFR ni de GOV.UK). El estado del proyecto es trabajo en curso: los pesos estan congelados a la espera de la evaluacion en test held-out y las cifras publicadas provienen solo de datos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT (QLoRA en entrenamiento) sobre transformer Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA con r=16, lora_alpha=32, lora_dropout=0,05 sobre modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA en 8 bits; inferencia documentada en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), libreria `peft`, tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507 mediante PEFT LoRA con rango 16, alpha 32 y dropout 0,05, atacando todas las proyecciones lineales de atencion y del bloque feed-forward (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se realizo con QLoRA en 8 bits (`paged_adamw_8bit`), 2 epocas, tasa de aprendizaje coseno de 2e-4 y enmascaramiento de perdida solo sobre la completacion del asistente (assistant-completion-only loss masking). El coste computacional declarado es de aproximadamente 55 minutos en una unica RTX 4070 Ti de 12 GB.

Los datos de entrenamiento son 2.000 ejemplos 100 % sinteticos, generados programaticamente y verificados por span, con `seed=42`, repartidos en 8 dominios cotidianos (prestaciones, sanidad, empleo/RRHH, banca, vivienda, garantias, educacion y seguros), mas negativos dificiles (citas de secciones, numeros de formulario y fechas que deben devolver `{"rules": []}`). El conjunto tiene cero solapamiento con benchmarks: no se uso ningun pasaje de eCFR ni de GOV.UK. La generacion y el entrenamiento son reproducibles desde `scripts/generate_synth_rules.py` y `scripts/train_extractor.py` (commit exacto `29f75e7`, sincronizado a `main` en `9309c54`). El SHA-256 de los pesos congelados de `adapter_model.safetensors` es `eef078c6225f1084073c654cc0d90bdef0c536685f459c76cc5a1ebd`.

## Capacidades

- Extraccion de reglas atomicas desde una frase o pasaje corto en ingles, en formato JSON tipado con tres familias: `numeric_bound`, `modality` y `exception`.
- Anclaje verbatim: cada regla incluye citas exactas del texto fuente.
- Normalizacion de unidades a unidades canonicas y determinacion de la polaridad de elegibilidad.
- Manejo de negativos dificiles: devuelve `{"rules": []}` ante citas de seccion, numeros de formulario y fechas.
- Procesamiento frase a frase de forma aislada, sin acceso al otro borrador ni al veredicto del proponente, lo que evita sesgo de confirmacion en la verificacion.
- Integracion con el paquete `rulediff` mediante `LLMExtractor` y con la CLI en modo Check.
- Paridad con el modelo base compartido en bf16 sin fusionar (PEFT + `disable_adapter()`) frente a `merge_and_unload()`: 0 diferencias en 468 decisiones de verificado/comprobado.
- Sin capacidades de vision, audio, tool calling ni agentes documentadas.

## Casos de uso

- Revision de avisos legales y su reescritura en lenguaje claro: el adaptador parsea cada frase citada en los casos limite propuestos por el modelo base y alimenta el verificador aritmetico racional de RuleDiff para confirmar si ambas condiciones discrepan en un valor numerico concreto.
- Auditoria de condiciones de elegibilidad en prestaciones publicas: a partir de frases como "Applicants must be aged 18 or older to apply", extrae limites numericos con unidades canonicas y polaridad para comprobar consistencia entre versiones de un texto.
- Control de calidad depoliticas de RRHH y planes de beneficios: transforma clausulas sobre edad, antiguedad o umbrales economicos en reglas tipadas verificables antes de publicar una nueva redaccion.
- Validacion de condiciones de seguros y garantias: identifica exclusiones (`exception`) y condiciones modales (`modality`) en polizas reescritas, permitiendo detectar cambios involuntarios de significado.
- Filtrado de falsos positivos en herramientas de revision documental: devuelve `{"rules": []}` ante citas de seccion, numeros de formulario o fechas, reduciendo el ruido en el informe final.
- Integracion como componente de un pipeline de verificacion en CI: la CLI `rulediff compare original.txt rewrite.txt --mode check --extractor qwen --adapter <repo> --html report.html` genera un informe HTML con los pares resaltados para revision humana.
- Investigacion en verificacion neuro-simbolica: sirve como ejemplo reproducible de extraccion estructurada con LoRA sobre un modelo de 4B y datos sinteticos, con scripts de generacion y entrenamiento publicados.

## Benchmarks y rendimiento

Los datos siguientes provienen del split de desarrollo controlado de RuleDiff (468 pares en configuraciones bare, Phi-4-mini embedded y SmolLM3 embedded; 78 ediciones plantadas y 78 gemelos fieles por configuracion) y no son resultados de test held-out.

| Metrica | Resultado |
|---|---|
| Comprobacion selectiva de testigos (`Checker + v1-synth LoRA`) sobre propuestas de Qwen3-4B-Instruct-2507 | 100/122 = 82,0 % de validez sin comprobar |
| Validez en casos comprobados (tres configuraciones) | 30/30 (100,0 %), 29/30 (96,7 %), 26/27 (96,3 %); 85/87 (97,7 % agregado) |
| Separacion de gemelos comprobados | 30/39, 28/39, 26/39 = 84/117 (mas del doble que los 40/117 del extractor base zero-shot) |
| Items fieles que reciben un caso comprobado | 0/78, 0/78, 0/78 |
| Paridad entre PEFT bf16 sin fusionar + `disable_adapter()` y `merge_and_unload()` | 0/468 diferencias en decisiones comprobado/verificado |
| VRAM maxima | 9,3 GB en RTX 4070 Ti (12 GB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB en bf16 con modelo base compartido y `disable_adapter()` para el modo Check en vivo.
- GPU recomendadas: RTX 4070 Ti de 12 GB verificada para el flujo documentado; el entrenamiento se completo en la misma GPU en unos 55 minutos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM (por ejemplo, RTX 4070 Ti); no se documenta comportamiento en tarjetas de 8 GB.
- Opciones de despliegue: paquete `rulediff` con dependencias neurales (`torch>=2.6`, `transformers>=5,<6`, `accelerate>=1,<2`, `peft>=0.18,<1`), carga directa via PEFT o `LLMExtractor`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rulediff-extractor-qwen3-4b-lora (este) | Adaptador LoRA r=16 sobre Qwen3-4B-Instruct-2507 | No disponible | Extraccion de reglas JSON tipadas con citas verbatim, en ingles | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Extractor base zero-shot (Qwen3-4B-Instruct-2507 sin adaptador) | 4B | No disponible | Mismo prompt sin ajuste; segun la model card, separa 40/117 gemelos frente a 84/117 del adaptador | Apache 2.0 (modelo base) | Hugging Face |
| Phi-4-mini (configuracion embedded en la evaluacion de RuleDiff) | No disponible | No disponible | Usado como variante de integracion en los pares de desarrollo | No disponible en la informacion | No disponible en la informacion |
| SmolLM3 (configuracion embedded en la evaluacion de RuleDiff) | No disponible | No disponible | Usado como variante de integracion en los pares de desarrollo | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Solo ingles y cobertura limitada a tres familias de reglas (`numeric_bound`, `modality`, `exception`).
- Peligro de polaridad en negaciones: el adaptador puede interpretar cotas superiores negadas como "The deposit cannot exceed $500" como condicion excluyente `NOT (x <= 500)` en lugar de `x <= 500`, segun el documento `evals/alignment/ROLES.md`.
- Ambito de una sola frase: parsea cada frase de forma aislada y no puede verificar por si mismo que dos citas de borradores distintos se refieran al mismo sujeto o rol; siempre hay que confirmar el emparejamiento resaltado en el informe de RuleDiff.
- Estado de trabajo en curso: los pesos estan congelados antes de la evaluacion en test held-out; todas las cifras publicadas son de desarrollo y se sustituiran por resultados de test en la release.
- Riesgo de alucinacion en la extraccion de citas: aunque el entrenamiento es 100 % verificado por span, no se documentan tasas de error de citas en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen/Qwen3-4B-Instruct-2507.
- No es asesoramiento legal: RuleDiff es una ayuda de revision y nunca certifica que dos borradores tengan significado identico.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/rulediff-extractor-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada
