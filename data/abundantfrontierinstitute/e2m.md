# AbundantFrontierInstitute/e2m

## Resumen

E2M (English to machine code) es un conjunto de adaptadores PEFT (LoRA y QLoRA) publicados por el Abundant Frontier Institute, un proyecto de investigación orientado a construir un modelo capaz de recibir una descripción en inglés de una función y producir código máquina x86-64. Los adaptadores se montan sobre dos modelos base de la familia Qwen2.5-Coder-Instruct (7B y 1,5B), ambos con licencia Apache-2.0, y se distribuyen en subcarpetas independientes dentro del repositorio, cargables mediante PEFT con el parámetro `subfolder`.

El hallazgo práctico del proyecto es que el sistema más fiable no genera ensamblador directamente, sino que escribe C y deja que `gcc` lo compile: el adaptador `c-only-7b` obtiene 46/78 en pass@1 greedy (56/78 en pass@5) sobre un conjunto de evaluación congelado de 78 tareas, y `c-then-asm` alcanza 48/78 en pass@1 (61/78 en pass@5) en modo híbrido con compilación `-O2` o `-Os`. Los adaptadores de traducción directa de inglés a ensamblador rinden mucho peor (entre 2/78 y 7/78 en pass@1) y se publican principalmente por reproducibilidad.

El interés del repositorio es doble: por un lado, documenta de forma transparente una línea de investigación con resultados negativos incluidos; por otro, ofrece adaptadores reutilizables y ligeros (el repositorio completo ocupa 2,4 GB) que permiten experimentar con generación de código de bajo nivel sobre modelos Qwen2.5-Coder sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA / QLoRA) sobre modelos base transformer Qwen2.5-Coder-Instruct (7B y 1,5B) |
| Parametros totales | No disponible (depende del adaptador y del modelo base; el repo pesa 2,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder) |
| Tipos de cuantizacion | QLoRA (cuantizacion durante el entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible (las descripciones de entrada del proyecto estan en ingles) |
| Licencia | Apache-2.0 (adaptadores y modelos base) |
| Formato de pesos | safetensors (adaptadores PEFT), libreria `peft` |

## Arquitectura y entrenamiento

Los adaptadores se entrenan sobre Qwen2.5-Coder-7B-Instruct y Qwen2.5-Coder-1.5B-Instruct mediante LoRA y QLoRA, con un flujo que incluye destilacion y DPO en algunas variantes. El repositorio agrupa nueve adaptadores publicados: `c-only-7b` y `c-then-asm` (QLoRA sobre 7B, orientados a generar C y C seguido de ensamblador), `qlora7b-v2`, `qlora7b`, `asm-distill-7b` y `asm-distill-7b-v2` (QLoRA sobre 7B para ensamblador directo), y `dpo2`, `lora2` y `lora1` (LoRA/DPO sobre 1,5B para ensamblador directo). Un run de DPO de la ronda 2 que colapso a 0/78 no se publica.

Las destilaciones `asm-distill-7b` y `asm-distill-7b-v2` se entrenan sobre las bajadas a ensamblador que `gcc` produce a partir del C correcto generado por `c-only-7b`. El proyecto evalua con un conjunto congelado de 78 tareas y, en algunos adaptadores, con bucles de reparacion de k = 8 muestras y R = 3 rondas usando retroalimentacion unicamente de tests visibles. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros concretos de LoRA.

## Capacidades

- Generacion de codigo C a partir de descripciones en ingles (`c-only-7b`, `c-then-asm`).
- Generacion de ensamblador x86-64 a partir de descripciones en ingles (adaptadores directos, con rendimiento limitado).
- Generacion hibrida C + ensamblador con compilacion posterior mediante `gcc -O2` o `-Os`.
- Reparacion iterativa de codigo en bucles con retroalimentacion de tests visibles (k = 8 muestras, R = 3 rondas).
- Destilacion de bajadas a ensamblador producidas por `gcc` a partir de C generado por el modelo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Generacion de funciones C a partir de especificaciones en lenguaje natural: `c-only-7b` produce C compilable con `gcc -O2` en 46 de 78 tareas held-out, util como primer borrador en pipelines de sintesis de codigo de bajo nivel.
- Prototipado de rutinas de bajo nivel con compilacion hibrida: `c-then-asm` genera C y ensamblador, y el flujo hibrido con `gcc -O2` o `-Os` alcanza 48/78 pass@1, adecuado para experimentar con generacion asistida de codigo maquina.
- Investigacion en traduccion de lenguaje natural a codigo maquina: el repositorio publica resultados por ronda y adaptador, lo que permite reproducir y comparar enfoques directos frente a hibridos.
- Evaluacion de destilacion de compiladores: los adaptadores `asm-distill-7b` y `asm-distill-7b-v2` sirven para estudiar si destilar las bajadas de `gcc` mejora la generacion directa de ensamblador.
- Bucles de reparacion automatica de codigo: el esquema de k = 8 muestras y R = 3 rondas con tests visibles puede integrarse en sistemas de sintesis programatica con verificacion.
- Base para fine-tuning adicional: al ser adaptadores PEFT sobre Qwen2.5-Coder, se pueden combinar o continuar entrenando sobre modelos base Apache-2.0 en entornos de investigacion.
- Experimentacion en entornos con recursos limitados: los adaptadores sobre Qwen2.5-Coder-1.5B (`lora1`, `lora2`, `dpo2`) permiten probar el enfoque en GPU de gama consumer.

## Benchmarks y rendimiento

Conjunto held-out de 78 tareas congeladas; pass@1 / pass@5 greedy salvo indicacion.

| Subfolder | Base | Metodo | Salida | Held-out |
|---|---|---|---|---|
| c-only-7b | Qwen2.5-Coder-7B-Instruct | QLoRA | C | C + gcc -O2: 46/78, 56/78 pass@5 (ronda 4) |
| c-then-asm | Qwen2.5-Coder-7B-Instruct | QLoRA | C y luego ensamblador | Asm propio: 7/78, 9/78 pass@5; hibrido gcc -O2: 48/78, 61/78 pass@5; loop 19/78 (ronda 4) |
| qlora7b-v2 | Qwen2.5-Coder-7B-Instruct | QLoRA | Ensamblador | 5/78, 12/78 pass@5; loop 12/78 (ronda 4) |
| qlora7b | Qwen2.5-Coder-7B-Instruct | QLoRA | Ensamblador | 5/78, 8/78 pass@5 (ronda 1 / 2b) |
| dpo2 | Qwen2.5-Coder-1.5B-Instruct | DPO desde lora2 | Ensamblador | 2/78, 2/78 pass@5 (ronda 3) |
| lora2 | Qwen2.5-Coder-1.5B-Instruct | LoRA | Ensamblador | 4/78, 5/78 pass@5; loop 10/78 (ronda 4) |
| lora1 | Qwen2.5-Coder-1.5B-Instruct | LoRA | Ensamblador | 2/78, 5/78 pass@5; loop 6/78 (ronda 2b) |
| asm-distill-7b | Qwen2.5-Coder-7B-Instruct | QLoRA | Ensamblador | 5/78, 8/78 pass@5; loop 8/20 parcial (ronda 5b) |
| asm-distill-7b-v2 | Qwen2.5-Coder-7B-Instruct | QLoRA | Ensamblador | 4/78, 7/78 pass@5; loop 4/10 parcial (ronda 5b) |

Los bucles de reparacion usan k = 8 muestras y R = 3 rondas con retroalimentacion solo de tests visibles; la puntuacion de loop es "pasa todos los tests" sobre 78.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base (Qwen2.5-Coder-7B-Instruct o 1.5B) y de la precision de carga. Los adaptadores en si son ligeros dentro de un repositorio de 2,4 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no confirmado; los adaptadores sobre el modelo base de 1,5B son los candidatos mas plausibles para GPU consumer, pero no hay datos de VRAM publicados.
- Opciones de despliegue: carga mediante `transformers` + `peft` con `PeftModel.from_pretrained(base, repo_id, subfolder="...")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Como referencia interna del propio proyecto, los adaptadores se comparan entre si sobre el mismo conjunto held-out de 78 tareas (ver tabla de benchmarks): el enfoque hibrido C + `gcc` (`c-then-asm`, 48/78 pass@1) supera claramente a la generacion directa de ensamblador (2/78 a 7/78 pass@1).

| Enfoque | Pass@1 | Pass@5 | Observaciones |
|---|---|---|---|
| C + gcc (c-only-7b) | 46/78 | 56/78 | Salida C compilada con gcc -O2 |
| Hibrido C + asm (c-then-asm) | 48/78 | 61/78 | gcc -O2 o -Os |
| Ensamblador directo (mejor: qlora7b-v2) | 5/78 | 12/78 | Sin compilador |
| Ensamblador directo (peor: dpo2) | 2/78 | 2/78 | Modelo base 1,5B |

## Limitaciones y advertencias

- El rendimiento de la generacion directa de ensamblador x86-64 es muy bajo (2/78 a 7/78 pass@1); el sistema solo es practico en modo hibrido con `gcc`.
- Los adaptadores `asm-distill-7b` y `asm-distill-7b-v2` no superan a los adaptadores directos anteriores en held-out (5/78 y 4/78 greedy).
- El run de DPO de la ronda 2 colapso a 0/78 y no se publica; indica inestabilidad en ese tipo de entrenamiento.
- Los datos de entrenamiento, el numero de tokens y la composicion del dataset no estan documentados en la informacion disponible.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera del dominio de generacion de codigo C/ensamblador.
- Los idiomas soportados no estan documentados; las descripciones de entrada del proyecto estan en ingles.
- La licencia Apache-2.0 se aplica tanto a los adaptadores como a los modelos base Qwen2.5-Coder-Instruct, pero el uso debe cumplir ambas licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion de la comunidad.
- Las puntuaciones de los bucles de reparacion usan solo tests visibles, por lo que pueden sobreestimar el rendimiento en tareas nuevas.

## Enlaces

- Hugging Face: https://huggingface.co/AbundantFrontierInstitute/e2m
- GitHub del proyecto: https://github.com/abundantfrontier/e2m
- Living papers: https://abundantfrontier.org/lab/e2m/
- Web del instituto: https://abundantfrontier.org/
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base 1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
