# ggufvault/keyboard-gemma4-e2b-i1-GGUF

## Resumen

`ggufvault/keyboard-gemma4-e2b-i1-GGUF` es una cuantización en formato GGUF (perfil `IQ4_XS` con protección de tensores de salida y embeddings en `Q8_0`) del modelo `makes-sense/keyboard-gemma4-e2b`, un modelo afinado para tareas de teclado: autocompletado de texto y corrección de erratas (*typo correction*). Lo publica el usuario `ggufvault` y deriva del modelo base de Google `google/gemma-4-E2B-it`, con arquitectura `Gemma4ForConditionalGeneration`.

El modelo está orientado a un caso de uso muy concreto: asistir al usuario mientras escribe, completando frases (por ejemplo, en chats o en mensajes de commit) y detectando y corrigiendo erratas en tiempo real. Según las cifras del modelo base, `makes-sense/keyboard-gemma4-e2b` mejora notablemente a Gemma 4 E2B en ahorro de pulsaciones y en precisión de corrección, por lo que esta cuantización busca hacer viable su despliegue local en equipos de consumo.

Con 4.628.569.635 parámetros en los metadatos del Hub (5,10B según la model card) y un repositorio de 4,0 GB, esta variante `i1-GGUF` está pensada para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (familia Gemma 4) |
| Parametros totales | 4.628.569.635 según metadatos del Hub (5,10B según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` (iMatrix / `sota_protect`, con `Q8_0` en tensores de salida y embeddings). K-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en repositorio separado `ggufvault/keyboard-gemma4-e2b-GGUF` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Gemma4ForConditionalGeneration`, la clase de modelos condicionales de la familia Gemma 4, que admite entrada de texto (la model card incluye la etiqueta `image-text-to-text`, aunque el pipeline declarado es `text-generation`). El modelo base `makes-sense/keyboard-gemma4-e2b` parte de `google/gemma-4-E2B-it` y se afina sobre el dataset `makes-sense/keyboard-train`; entre las etiquetas figuran `grpo`, lo que indica uso de *Group Relative Policy Optimization* en el ajuste, aunque no se detallan hiperparámetros, número de tokens de entrenamiento ni composición exacta del dataset.

La cuantización de esta variante se generó con llama.cpp usando cuantización no lineal `IQ4_XS` calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat embebida es el formato de turnos de Gemma 4 (`Gemma 4 Turn Format`, lista para `--jinja`), con tokens de parada `<turn|>` y `<eos>`. Los valores por defecto de muestreo del `generation_config.json` del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Autocompletado de texto orientado a teclado: sugiere continuación de frases en chats y mensajes de commit (métrica "keystrokes saved per prompt").
- Corrección de erratas automática en tiempo real, tanto en texto de chat como en mensajes de commit y erratas reales extraídas de commits.
- Función de "guard" o filtro de seguridad: clasifica mensajes mixtos con una precisión equilibrada de 0,895 y retiene mensajes de riesgo (95,1% a 20 falsas retenciones por cada 1.000).
- Generación de texto conversacional con plantilla de chat de Gemma 4 y soporte de `--jinja`.
- Capacidad multimodal de entrada según la etiqueta `image-text-to-text` (no detallada en la model card).
- Soporte de *tool calling* a través de la plantilla Jinja de Gemma 4 (la plantilla publicada menciona bucles de llamada a herramientas).
- No se documentan capacidades de audio ni modo de razonamiento explícito.

## Casos de uso

- Autocompletado en editores de código y entornos de desarrollo: el modelo genera continuaciones de texto mientras el desarrollador escribe, reduciendo pulsaciones en mensajes de commit (mejora de +1.441 pulsaciones por prompt frente a Gemma 4 E2B según las cifras del base).
- Corrección de erratas en chats de soporte o mensajería: detecta y corrige slips en mensajes de usuario con un ahorro medido de +229,3 pulsaciones por 100 palabras (1 error cada 50) frente al base.
- Generación asistida de mensajes de commit: sugiere y corrige el mensaje de commit en flujos de Git, tanto en autocompletado como en corrección de erratas reales de commits (+124,9 pulsaciones por 100 palabras).
- Filtro de seguridad en plataformas de mensajería: usa la capacidad "guard" para retener mensajes peligrosos con 95,1% de retención al 2% de falsos positivos, adecuado como capa previa a un sistema de moderación.
- Asistente de escritura local en aplicaciones de escritorio: al ser un GGUF `IQ4_XS` de ~4 GB, puede integrarse en editores o apps con inferencia 100% local mediante llama.cpp u Ollama sin depender de la nube.
- Prototipado de asistentes de escritura para inglés en entornos con privacidad estricta: al ejecutarse en LM Studio u Open WebUI, permite probar el modelo sin enviar datos a servidores externos.
- Evaluación comparativa de cuantizaciones: el repositorio separado con K-quants estándar permite contrastar calidad y velocidad frente a `IQ4_XS` en el mismo hardware.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base `makes-sense/keyboard-gemma4-e2b` (cifras previas a la cuantización):

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Modelo base afinado | Cambio |
|---|---|---|---|---|
| Autocompletado (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Autocompletado (pulsaciones ahorradas por prompt) | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Corrección (pulsaciones ahorradas por 100 palabras, 1 error cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Corrección | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Corrección | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (exactitud equilibrada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (retención con 20 falsas retenciones por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 puntos [+10,4, +24,9] |

No hay benchmarks publicados específicamente para esta cuantización `IQ4_XS`.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 4,0 GB, por lo que la inferencia en `IQ4_XS` requiere del orden de 4-5 GB de VRAM o memoria unificada, más la caché KV según el contexto elegido.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; tarjetas de gama media como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4070 funcionan cómodamente.
- GPU de consumo: sí, cabe en la mayoría de GPU consumer con 8 GB o más, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas citadas en la model card); el repositorio usa `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/keyboard-gemma4-e2b-i1-GGUF` | 4,63B (metadatos) / 5,10B (card) | no disponible | Autocompletado + corrección de erratas | Apache 2.0 | GGUF, llama.cpp, Ollama, LM Studio |
| `makes-sense/keyboard-gemma4-e2b` | no disponible | no disponible | Autocompletado + corrección (modelo base) | Apache 2.0 | Hugging Face |
| `ggufvault/keyboard-gemma4-e2b-GGUF` | no disponible | no disponible | Igual, con K-quants estándar | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Chat generalista (modelo de partida) | Apache 2.0 (según este repo) | Hugging Face |

No se dispone de modelos comparables con benchmarks publicados de tareas de teclado más allá de Gemma 4 E2B.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en español u otros idiomas no está documentado.
- Contexto: la longitud de contexto no figura en la información disponible, lo que dificulta planificar conversaciones largas.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad; en tareas de autocompletado y corrección, una sugerencia errónea puede degradar la experiencia del usuario.
- La cuantización `IQ4_XS` puede introducir pequeñas pérdidas de calidad respecto al modelo base; se recomienda validar en el caso de uso concreto antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo de partida `google/gemma-4-E2B-it` en su ficha original.
- La model card menciona la etiqueta `image-text-to-text`, pero la información disponible no detalla cómo se activan o funcionan las capacidades de imagen en esta cuantización.
- Los benchmarks proceden del modelo base sin cuantizar; no hay mediciones específicas sobre el GGUF.

## Enlaces

- [ggufvault/keyboard-gemma4-e2b-i1-GGUF en Hugging Face](https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF)
- [makes-sense/keyboard-gemma4-e2b (modelo base)](https://huggingface.co/makes-sense/keyboard-gemma4-e2b)
- [google/gemma-4-E2B-it (modelo original)](https://huggingface.co/google/gemma-4-E2B-it)
- [ggufvault/keyboard-gemma4-e2b-GGUF (K-quants estándar)](https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF)
- [llama.cpp (repositorio)](https://github.com/ggml-org/llama.cpp)
- [Perfil de ggufvault en Hugging Face](https://huggingface.co/ggufvault)
