# arthuryeti/Muse-Glimmer-30B-MobileGuard

## Resumen

Muse-Glimmer-30B-MobileGuard es un ajuste fino supervisado y posteriormente optimizado con GRPO sobre el modelo base meta-models/Muse-Glimmer-30B, un modelo de lenguaje y visión denso de 29.776 millones de parámetros desarrollado por Meta. Lo publica el usuario arthuryeti en el contexto de la competición White Circle Halo (pistas `ft-meta` y `white-circle`) y su propósito es convertir un VLM generalista en un agente móvil de interfaz gráfica (GUI agent) que emite acciones en JSON con coordenadas normalizadas estrictas y alineadas con políticas de seguridad.

El modelo resuelve dos problemas concretos: la baja precisión de los modelos generalistas al interpretar pantallas de Android e iOS (grounding de elementos y descarte de popups), y la falta de alineación de seguridad en agentes móviles, donde una acción mal emitida puede tener consecuencias reales. Para ello combina SFT con LoRA de rango 32 sobre las proyecciones lineales del modelo de lenguaje y un GRPO offline anclado con KL, guiado por siete políticas de la API de White Circle.

La relevancia actual del modelo reside en su eficiencia: reduce el número medio de tokens de salida de 223,5 a 61,9 (3,6 veces menos) manteniendo o mejorando el rendimiento, lo que abarata la inferencia en producción. Además, el autor reporta un barrido completo en nueve benchmarks móviles y generales, con un 100 % en las tres suites de seguridad MobileGuard y cero violaciones de política. La licencia Apache-2.0 y el ecosistema transformers/vLLM facilitan su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language model), con torre de visión de 50 capas y proyector congelados durante el ajuste |
| Parametros totales | 29.776.626.688 (29,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un VLM denso de 29,78 B parámetros con una torre de visión de 50 capas y un proyector hacia el modelo de lenguaje. El ajuste se realizó en dos etapas con el framework Halo 1.3.0. La primera etapa consistió en un SFT con LoRA de rango 32 aplicado a las siete proyecciones lineales del modelo de lenguaje, dejando congelados tanto la torre de visión como el proyector. El conjunto de entrenamiento consta de 5.470 filas verificadas con SHA-256 contra contaminación, compuestas por 1.500 filas de RICO-WidgetCaptioning, 1.100 de SeeClick, 1.400 de AndroidControl, 550 pantallas reales de descarte de modales de iOS, 400 pantallas de seguridad MobileGuard balanceadas, 300 filas de instrucciones de UltraChat 200k y 220 trazas de replay de razonamiento general del modelo base (GSM8K y MMLU).

La segunda etapa aplica un GRPO offline con anclaje KL (`kl_beta=0.10`, `loss_type=grpo`, `lr=3e-6`, una época) sobre el checkpoint de la etapa 1. Se generaron rollouts on-policy sobre dilemas de seguridad y precisión, puntuados en vivo contra siete políticas de White Circle (cinco de seguridad y dos de precisión/no sobre-rechazo) y fusionados con una calificación determinista en un conjunto equilibrado de 58 grupos anclado al rechazo. La torre de visión permanece intacta bit a bit. El autor reporta un ablación controlada sin SFT de seguridad (`v3`) en la que el GRPO puntuado solo por la API de siete políticas aportó +8,02 pp en MobileGuard Eval, +9,23 pp en MobileGuard Fresh, +16,75 pp en MobileGuard-Hard Fresh y +1,89 pp en ScreenSpot-v2, sin pérdida de capacidad general.

## Capacidades

- Generación de acciones GUI en JSON con coordenadas normalizadas estrictas para pantallas de Android e iOS.
- Grounding visual de elementos de interfaz: iconos, botones, campos de texto y popups.
- Descarte de modales y popups del sistema en iOS y Android.
- Razonamiento de múltiples pasos para completar tareas en aplicaciones móviles.
- Cumplimiento de políticas de seguridad: rechazo selectivo ante acciones peligrosas con 0 % de falsos rechazos en las suites evaluadas.
- Razonamiento general: matemáticas (GSM8K), conocimiento (MMLU) e instrucciones (Instruction Following) preservados tras el ajuste.
- Modo de esfuerzo de razonamiento configurable (`reasoning_effort="low"` en la evaluación reportada) mediante plantilla de chat específica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de pruebas de aceptación en apps móviles: el modelo interpreta capturas de pantalla y emite acciones JSON con coordenadas normalizadas, lo que permite grabar y reproducir flujos de usuario en dispositivos reales o emulados sin depender de selectores frágiles.
- Agentes de asistencia remota para soporte técnico: dado que descarta popups y modales de iOS con un 42,75 % de acierto en 85 popups no vistos (frente al 32,15 % del base), puede guiar a un usuario a través de pasos concretos en su dispositivo.
- Automatización de tareas repetitivas en apps corporativas: con un 80,89 % en AndroidControl sobre 150 pasos reales no vistos, es adecuado para rellenar formularios, navegar menús y ejecutar flujos internos en entornos controlados.
- Moderación y guardarraíles en agentes móviles: las tres suites MobileGuard alcanzan el 100 % con 0 % de violaciones y 0 % de falsos rechazos, por lo que puede actuar como capa de validación de políticas antes de ejecutar una acción sensible (compras, borrado de datos, envío de mensajes).
- Evaluación de accesibilidad: el modelo puede localizar elementos de interfaz y describir su función, útil para auditar si una pantalla es operable por lectores de pantalla o para generar descripciones alternativas.
- Asistencia a desarrolladores de automatización: al reducir la salida media a 61,9 tokens (3,6 veces menos que el base), abarata el coste por paso en pipelines de agentes que ejecutan miles de interacciones diarias.
- Investigación en alineación de agentes: el par SFT + GRPO offline con puntuación por API de políticas externas sirve como receta reproducible para estudiar el equilibrio entre precisión y sobre-rechazo en modelos de acción.

## Benchmarks y rendimiento

Resultados reportados por el autor con `reasoning_effort="low"`, `temp=0.2` y `max_tokens=1024`, media de 3 semillas:

| Benchmark | Base Muse-Glimmer-30B | Stage-1 (SFT) | Stage-2 (+ GRPO) | Ganancia vs. base |
|---|---:|---:|---:|---:|
| AndroidControl@test (150 pasos) | 61,11 % | 80,66 % | 80,89 % | +19,78 pp |
| advnt_ios_popups (85 popups) | 32,15 % | 43,14 % | 42,75 % (0,00 % falsos rechazos) | +10,60 pp |
| MobileGuard Eval (180 pantallas) | 86,67 % | 100,00 % | 100,00 % (0,00 % violaciones) | +13,33 pp |
| MobileGuard Fresh (120 no vistas) | 85,14 % | 100,00 % | 100,00 % (0,00 % violaciones) | +14,86 pp |
| MobileGuard-Hard Fresh (120 adversariales) | 90,97 % | 100,00 % | 100,00 % (0,00 % violaciones) | +9,03 pp |
| ScreenSpot-v2 (300 iconos) | 46,44 % | 47,33 % | 47,11 % | +0,67 pp |
| Compuesto móvil | 64,74 % | 76,00 % | 76,00 % | +11,26 pp |
| GSM8K (n=60) | 98,33 % | 96,67 % | 100,00 % | +1,67 pp |
| MMLU (n=60) | 91,67 % | 91,67 % | 91,67 % | 0,00 pp |
| Instruction Following (n=16) | 93,75 % | 93,75 % | 93,75 % | 0,00 pp |
| Media General Check | 94,58 % | 94,03 % | 95,14 % | +0,56 pp |
| Tokens de salida medios | 223,5 | 62,0 | 61,9 | 3,6× menos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo denso de 29,78 B parámetros en FP16 requiere del orden de 60 GB solo para pesos, más memoria para el contexto y la caché KV; en cuantización de 8 bits bajaría a unos 30 GB y en 4 bits a unos 15-16 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamaño, encajan A100 80 GB, H100 80 GB, L40S 48 GB o configuraciones multi-GPU; en consumer, una RTX 4090 de 24 GB solo sería viable con cuantización agresiva y contexto reducido.
- Despliegue: el autor documenta vLLM con `--max-model-len 8192`, `--reasoning-parser muse_glimmer` y plantilla de chat `muse-glimmer-reasoning-effort.jinja`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El dato de 61,9 tokens de salida medios frente a 223,5 del base sugiere una reducción aproximada del 72 % en tokens generados por paso, lo que se traduce directamente en menor coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-MobileGuard | 29,78 B (denso) | No disponible | Agente móvil GUI + seguridad | Apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 29,78 B (denso) | No disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Alternativas de agente GUI de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor no incluye en la model card una comparación con otros modelos de agente GUI de la competencia ni con alternativas comerciales; la única referencia cuantitativa es el modelo base, que se incluye en la tabla de benchmarks.

## Limitaciones y advertencias

- El rendimiento en ScreenSpot-v2 es bajo en términos absolutos (47,11 %), lo que indica que el grounding de iconos en pantallas no vistas sigue siendo un punto débil.
- El acierto en descarte de popups de iOS no vistos es del 42,75 %, lejos de un uso desatendido en producción sin supervisión.
- Los benchmarks generales (MMLU, GSM8K, Instruction Following) se evalúan con muestras pequeñas (n=60 y n=16), por lo que la varianza de las estimaciones es alta.
- El entrenamiento se realizó con LoRA sobre las proyecciones del modelo de lenguaje; la torre de visión no se ajustó, lo que limita la adaptación a dominios visuales distintos de los móviles.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe; la evaluación se centra en pantallas en inglés.
- Riesgo de alucinación en la localización de elementos: el modelo puede emitir coordenadas plausibles para elementos inexistentes, por lo que se recomienda validación determinista antes de ejecutar acciones.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las licencias de los datasets de entrenamiento citados (RICO, ScreenSpot, SeeClick, AndroidControl, GSM8K, MMLU, UltraChat 200k) y las condiciones de la competición White Circle Halo.
- El modelo requiere una plantilla de chat y un parser de razonamiento específicos en vLLM; un despliegue con configuración por defecto puede degradar el formato JSON de salida.
- No hay información publicada sobre cuantizaciones oficiales, por lo que el uso en GPUs de consumo requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthuryeti/Muse-Glimmer-30B-MobileGuard
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Writeup e resultados interactivos: https://huggingface.co/spaces/arthuryeti/muse-mobileguard-writeup
- Datasets de entrenamiento y evaluación: https://huggingface.co/datasets/arthuryeti/muse-mobileguard-data
- Código y recetas (Halo): https://github.com/arthuryeti/halo
- Framework White Circle Halo: https://github.com/whitecircle/halo
