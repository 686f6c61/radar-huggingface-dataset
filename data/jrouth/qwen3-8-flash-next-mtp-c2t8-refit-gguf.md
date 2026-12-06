# Jrouth/Qwen3.8-Flash-Next-MTP-C2T8-refit-GGUF

## Resumen

Qwen3.8-Flash-Next MTP draft head (refit) es un cabezal de predicción multi-token (MTP) para decodificación especulativa sobre el modelo Qwen3.8-Flash-Next. Lo publica el usuario Jrouth como parte del proyecto llama.cpp-lab, un conjunto de modificaciones medidas de llama.cpp para ejecutar modelos Qwen en GPUs AMD (Strix Halo y Radeon RX 7900 XTX vía Vulkan). No es un modelo generativo autónomo: es un modelo borrador (draft model) que propone tokens que el modelo objetivo verifica, de modo que solo afecta a la velocidad de inferencia, nunca al contenido de la salida.

El interés técnico está en que ha sido reajustado (refit) contra una recuantización concreta del modelo objetivo, la denominada C2T8, construida a partir de la versión UD-Q4_K_XL de unsloth y su imatrix. La recuantización desplaza ligeramente la distribución de salida del objetivo y degrada la aceptación de los borradores del cabezal original, sobre todo en las posiciones 2 y 3. El reajuste recupera esa pérdida y la supera: la aceptación en vivo pasa de 0,651 a 0,692.

El repositorio contiene únicamente pesos GGUF del cabezal (unos 3.878 millones de parámetros totales, 2,48 GiB por fichero), no el modelo completo. Se distribuye bajo la Qwen Community License 1.0, heredada del modelo base Qwen/Qwen3.8-Flash-Next.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) para decodificacion especulativa sobre un transformer Qwen3.8-Flash-Next; incluye atencion, proyeccion embedding/hidden, mezcladores de hiper-conexion, norms, router y experto compartido |
| Parametros totales | 3.878.549.248 |
| Parametros activos | no disponible (el cabezal entrena 89M parametros; los 512 expertos y las tablas de embedding/output permanecen congelados) |
| Longitud de contexto | 262.144 tokens en la configuracion de referencia (`-c 262144`) |
| Tipos de cuantizacion | GGUF con expertos en q4_K/q5_0 y el resto en q8_0/f32; fichero Q4DRAFT |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); dos variantes con pesos identicos, una para llama.cpp-lab y otra para upstream llama.cpp |

## Arquitectura y entrenamiento

El cabezal es un modulo MTP acoplado a Qwen3.8-Flash-Next que predice hasta tres tokens por paso de borrador. Se ha reajustado durante 2 epocas (unos 20 minutos en la iGPU Strix Halo) sobre aproximadamente 400.000 posiciones de tráfico de agente generado por el propio modelo, renderizado con su plantilla de chat. La pérdida es entropía cruzada suave contra la distribución top-20 del modelo objetivo en profundidades de borrador 1 a 3, desenrollada tal como opera la caché KV del borrador.

Los parámetros entrenados son la atención, la proyección embedding/hidden, los mezcladores de hiper-conexión, las norms, el router y el experto compartido (89M parámetros). Permanecen congelados los 512 expertos y las tablas de embedding/output. El reajuste responde a un problema medible: al recuantizar el modelo objetivo, su distribución de salida cambia y el cabezal original, entrenado contra los pesos originales, acepta menos borradores. La variante para upstream llama.cpp solo renombra tres tensores del mezclador de cabeza (`blk.48.nextn.hc_head_*` en lugar de `output_hc_*`); los pesos son idénticos.

## Capacidades

- Decodificación especulativa: propone tokens candidatos a profundidad 3 que el modelo objetivo verifica, acelerando la decodificación sin alterar la salida.
- Aceptación medida de 0,692 en vivo (8215/11871 borradores aceptados) frente a 0,651 del cabezal original.
- Aceptación por posición de borrador: 0,871 en posición 1, 0,810 en posición 2 y 0,771 en posición 3, con 2,119 tokens aceptados por ronda de 3.
- Compatibilidad con decodificación greedy y con muestreo (temperatura > 0) mediante `--spec-coupled` en el build de laboratorio, que comparte el ruido de muestreo entre borrador y objetivo.
- Integración con llama.cpp: soporte en el build de llama.cpp-lab y en upstream desde el PR #29761 (Qwen4Exp MTP, 2026-10-01).
- No genera texto de forma autónoma, no soporta tool calling ni agentes por sí mismo, y no tiene capacidades multimodales propias: su función es exclusivamente acelerar el modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en AMD: desplegar Qwen3.8-Flash-Next en una Strix Halo o RX 7900 XTX con Vulkan y este cabezal para subir de 38,7 a 40,0 tok/s en decodificación con el mismo hardware y el mismo modelo objetivo.
- Servicio de agente de terminal: el corpus de entrenamiento es en un 85% tráfico de agente de terminal, por lo que el cabezal está ajustado para cargas de trabajo de agentes que ejecutan comandos y razonan en varios pasos.
- Despliegue con contexto largo: la configuración de referencia usa 262.144 tokens de contexto, adecuada para sesiones de agente con historial extenso.
- Recuperación de rendimiento tras recuantizar: si se sirve la recuantización C2T8 del objetivo, este cabezal evita la pérdida de aceptación que sufre el cabezal original tras el cambio de distribución.
- Sustitución directa del cabezal original: en llama.cpp-lab basta con cambiar `-md` por este fichero; en upstream se usa la variante `-upstream`, sin cambios adicionales en el resto de la línea de comandos.
- Evaluación comparativa de decodificación especulativa: sirve como referencia reproducible para medir aceptación por posición de borrador y ganancia de decodificación en un servidor llama.cpp concreto.

## Benchmarks y rendimiento

A/B en vivo sobre AMD Strix Halo con Vulkan, llama.cpp-lab, profundidad MTP 3, np1, mismas 12 peticiones reales de agente y solo cambiando el fichero del borrador:

| Metrica | Cabezal original | Este cabezal |
|---|---|---|
| Aceptacion de borradores (contadores del servidor) | 0,651 (9241 / 14190) | 0,692 (8215 / 11871) |
| Decodificacion ponderada por tiempo | 38,7 tok/s | 40,0 tok/s (+3,4%) |
| Decodificacion, peticion mediana | 40,7 tok/s | 41,6 tok/s (+2,2%) |

Evaluación offline sobre tráfico de agente reservado (aceptación esperada por posición de borrador):

| Posicion | Original | Este cabezal |
|---|---|---|
| 1 | 0,839 | 0,871 |
| 2 | 0,781 | 0,810 |
| 3 | 0,741 | 0,771 |
| Aceptados por ronda de 3 tokens | 1,979 | 2,119 |

Prueba en upstream master `2e7c58c54` (iGPU Strix Halo, Vulkan, greedy, 3 prompts): carga y genera borradores con aceptación 0,776 frente a 0,801 del build de laboratorio, y decodificación de 45,2 frente a 46,7 tok/s.

## Requisitos de hardware

- VRAM para el cabezal: 2,48 GiB por fichero GGUF, adicionales a la memoria del modelo objetivo.
- VRAM del objetivo: no disponible en la información proporcionada; la configuración de referencia usa `-ngl 99` y `-ngld 99` (todas las capas en GPU).
- GPUs probadas: iGPU AMD Strix Halo y Radeon RX 7900 XTX con Vulkan/RADV. CUDA y ROCm no están probados.
- Cabe en GPU de consumo: sí, al menos en las AMD citadas; el cabezal por sí solo ocupa 2,48 GiB, pero el requisito real lo marca el modelo objetivo.
- Despliegue: llama-server de llama.cpp-lab o de upstream llama.cpp (desde el PR #29761). Flags de referencia: `--spec-type draft-mtp --spec-draft-n-max 3 --spec-coupled -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -lm mmap -lzm auto -c 262144 -np 1 --jinja`.
- Advertencia de despliegue: pasar siempre `-lm mmap` con Flash-Next, porque `auto` puede desactivar mmap para todos los dispositivos y cargar el fichero completo en RAM.
- Latencia y throughput: 40,0 tok/s de decodificación ponderada por tiempo en Strix Halo con este cabezal, frente a 38,7 tok/s con el original.
- Profundidad de borrador: 3 es la medida; la profundidad 2 resultó ligeramente peor en este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este cabezal (Jrouth, refit C2T8) | 3.878.549.248 | 262.144 (config. de referencia) | Borrador MTP para Qwen3.8-Flash-Next; aceptacion 0,692 en C2T8 | Qwen Community License 1.0 | Hugging Face, 123 descargas |
| Cabezal MTP original de Qwen3.8-Flash-Next | no disponible | no disponible | Borrador MTP; aceptacion 0,651 en C2T8 | Qwen Community License 1.0 | Incluido con el modelo base |
| Qwen3.8-Flash-Next (modelo objetivo) | no disponible | no disponible | Generacion, razonamiento, agentes | Qwen Community License 1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |

No se dispone de datos de otros cabezales de borrador comparables en la información proporcionada.

## Limitaciones y advertencias

- La ganancia de decodificación (+3,4% ponderada por tiempo, +2,2% en la mediana) está dentro del ruido de ejecución de aproximadamente el 3% de la máquina de medida; la ganancia de aceptación sí queda fuera de ese margen.
- El A/B en vivo se hizo con una sola tanda de 12 peticiones, muestra pequeña.
- El corpus de entrenamiento es en un 85% tráfico de agente de terminal; no se han medido otras cargas de trabajo (chat general, código, matemáticas).
- La ganancia medida corresponde a la recuantización C2T8; en otras cuantizaciones el cabezal funciona pero el rendimiento no está medido.
- Solo probado en AMD con Vulkan/RADV; CUDA y ROCm no están verificados.
- No es un modelo autónomo: no debe usarse como modelo generativo ni evaluarse con benchmarks tipo MMLU o HumanEval, que no aplican a un cabezal de borrador.
- Riesgo de alucinación: no aplica al contenido de la salida, ya que el modelo objetivo verifica cada token; el riesgo se limita a una menor tasa de aceptación si el cabezal se usa con un objetivo distinto al previsto.
- Licencia Qwen Community License 1.0: revisar sus condiciones antes de uso comercial, ya que no es una licencia permisiva tipo Apache 2.0 o MIT.
- Los sesgos conocidos del cabezal no están documentados en la información disponible; hereda en la práctica los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jrouth/Qwen3.8-Flash-Next-MTP-C2T8-refit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio llama.cpp-lab: https://github.com/routhjim/llama.cpp-lab
- Resumen del proyecto: https://routhjim.github.io/llama.cpp-lab/
- Write-up del refit: https://github.com/routhjim/llama.cpp-lab/blob/main/docs/flash-next-mtp-refit.md
- Scripts de refit: https://github.com/routhjim/llama.cpp-lab/tree/main/scripts/mtp-refit
- Herramienta mtp-dump: https://github.com/routhjim/llama.cpp-lab/tree/main/tools/mtp-dump
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- PR de soporte MTP en upstream (#29761): https://github.com/ggml-org/llama.cpp/pull/29761
