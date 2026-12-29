# fengye404/FlashCUA-Qwen3.5-0.8B

## Resumen
FlashCUA-Qwen3.5-0.8B es un modelo vision-language de 0,8B parametros (873.438.784 pesos reales) desarrollado por el usuario fengye404 como fine-tuning de Qwen/Qwen3.5-0.8B. Su proposito es actuar como operador de interfaz grafica (GUI agent / computer-use) mediante vision pura: recibe una captura de pantalla de 1280x736 y emite un unico comando en el lenguaje reducido FlashCUA (RIL), con coordenadas normalizadas en el rango 0..999, sin cadena de razonamiento.

El entrenamiento parte del dataset fengye404/FlashCUA-GUI-RIL-Dataset, compuesto por 16.879 transiciones SFT auditadas visualmente y 8.706 prompts de RL online verificable, sobre 29.417 capturas que cubren macOS, Windows, Linux y UIs web. El modelo se libera en BF16 (safetensors) con licencia Apache 2.0 y soporta chino e ingles.

Su relevancia radica en que un modelo de menos de 1.000 millones de parametros logra grounding de botones del 100 % (24/24, error mediano de 2,3 px) con pasos de inferencia de ~111 ms en cuantizacion 4-bit sobre Apple M5 Max, lo que lo hace viable para automatizacion local de escritorio sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Qwen3.5; pesos `Qwen3_5ForConditionalGeneration`, incluye pesos nativos `mtp.*`) |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | No disponible (no se declara configuracion MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo en este repo; MLX 4-bit y GGUF (`Q4_K_M`, `Q5_K_M`, `Q8_0`, `F16` + `mmproj`) en repos hermanos |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura multimodal de Qwen3.5 en configuracion de 0,8B parametros, con codificador visual y decodificador de texto, y se carga con la clase `Qwen3_5ForConditionalGeneration` mediante `transformers`. El repo en BF16 preserva los pesos nativos `mtp.*` del modelo base.

El post-entrenamiento se divide en dos etapas: una fase SFT sobre 16.879 transiciones vislumbradas y auditadas manualmente a 1280x736, y una fase de RL online con 8.706 prompts verificables y GRPO (el autor lo denomina "Online DR-GRPO"). Todo el pipeline unifica el 100 % de las coordenadas a enteros normalizados 0..999, sin solapamiento entre particiones de entrenamiento y evaluacion. La innovacion clave es el formato RIL zero-CoT: el modelo emite comandos como `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!` o `fail!`, y compuestos como `type!"...">key!return`. En inferencia se fuerza el prefijo con etiquetas think vacias seguidas de `«` y se detiene la generacion al emitir `»`.

## Capacidades
- Grounding visual de elementos de interfaz: localizacion de botones, campos y controles a partir de la captura de pantalla.
- Emision de acciones GUI completas en un unico comando RIL: clic, doble clic, clic derecho, movimiento, arrastre, scroll, escritura, pulsacion de teclas y comandos compuestos.
- Coordenadas unificadas normalizadas 0..999 independientes de la resolucion de origen.
- Ejecucion zero-CoT: el modelo no genera texto de razonamiento intermedio, lo que minimiza latencia y precio en tokens.
- Control multi-paso en bucle cerrado (formularios, tareas de escritorio y web) con re-alimentacion de la captura en cada paso.
- Deteccion de fin de tarea o de fallo mediante los comandos `done!` y `fail!`.
- Operacion multiplataforma: macOS, Windows, Linux y UIs web.
- Multilingue en chino e ingles (prompts de instruccion y contenido de pantalla).
- Vision pura: no requiere arbol de accesibilidad ni DOM.

## Casos de uso
- Grounding de botones para agentes de escritorio: dado un objetivo en lenguaje natural, el modelo devuelve la coordenada exacta con error mediano de 2,3 px, lo que permite construir agentes que minimizan clics fallidos antes de ejecutar.
- Automatizacion de formularios en bucle cerrado: el modelo completa flujos de 8 pasos reinyectando capturas; con la variante 4B alcanza 8/8 episodios, mientras que la 0.8B resuelve 2/8 con un 60,8 % de progreso por hito.
- Operacion remota y accesibilidad: procesamiento local en equipos de usuario (GPU de consumo o Apple Silicon) para asistir a personas con movilidad reducida en tareas repetitivas de interfaz.
- Pruebas end-to-end de aplicaciones: generacion de acciones guiadas por vision para validacion de regresiones de UI sin locators XPath ni selectores CSS.
- Ejecucion en tiempo real: a ~111 ms por paso en 4-bit, es adecuado para reflexos de clic continuos (benchmark Aim: 10/10 en 1,78 s sobre Apple M5 Max).
- Despliegue en el borde o entornos aislados: al ocupar ~1,0 GB en 4-bit y licenciarse en Apache 2.0, puede incrustarse en agentes locales sin conexion a servicios en la nube.
- Control de aplicaciones de escritorio en Linux/Windows mediante el repo GGUF con `mmproj`, integr\u00e1ndose en pipelines de automatizacion local.

## Benchmarks y rendimiento
El autor publica resultados en vision pura a 1280x736 con cuantizacion 4-bit sobre Apple M5 Max:

| Modelo | Memoria activa | Paso mediano | UI grounding (24) | Flujos de formulario (8) | Accion completa escritorio (24) | 10-Target Aim | Live 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | — | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3 %) | 6/8 | 9/24 (37,5 %) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B (este modelo) | 0,99 GB | 111 ms | 24/24 (100,0 %) | 2/8 | 14/24 (58,3 %) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 218 ms | 24/24 (100,0 %) | 2/8 | 20/24 (83,3 %) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B | 3,03 GB | 322 ms | 24/24 (100,0 %) | 8/8 (100,0 %) | 21/24 (87,5 %) | 3,49 s (10/10) | 5/7 (autocorreccion visual) |

No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- VRAM/inferencia estimada: ~0,99 GB activos en 4-bit (MLX o GGUF); ~2,0 GB en BF16 para este repo de 3,5 GB en disco.
- GPU recomendadas: cualquiera con >=4 GB de memoria; el autor reporta pruebas en Apple M5 Max. No hay datos especificos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, desde tarjetas de 4-6 GB (RTX 3060, RTX 4060, etc.) en cuantizacion 4-bit.
- Opciones de despliegue: `transformers` (BF16 universal), MLX-4bit en Apple Silicon, GGUF con `llama.cpp`/Ollama/LM Studio y soporte del pipeline `image-text-to-text`.
- Latencia y throughput: 111 ms por paso en 4-bit (mediana) sobre Apple M5 Max; ~1,78 s para 10 clics reflexivos consecutivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI | Flujos formulario | Accion completa | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| FlashCUA-Qwen3.5-0.8B | 873 M | No disponible | 24/24 | 2/8 | 14/24 | Apache 2.0 | HF (transformers, MLX-4bit, GGUF) |
| Qwen3.5-4B (sin post-entrenar) | ~4 B | No disponible | 14/24 | 6/8 | 9/24 | No disponible en la info | HF |
| FlashCUA-Qwen3.5-2B | ~2 B | No disponible | 24/24 | 2/8 | 20/24 | Apache 2.0 | HF (transformers, MLX-4bit, GGUF) |
| FlashCUA-Qwen3.5-4B | ~4 B | No disponible | 24/24 | 8/8 | 21/24 | Apache 2.0 | HF (transformers, MLX-4bit, GGUF) |
| Qwen4-35B-A3B (sin post-entrenar) | 35 B / A3B | No disponible | — | — | — | No disponible en la info | HF |

## Limitaciones y advertencias
- El modelo 0.8B obtiene 0/7 en la tarea zero-shot sobre el sitio real kyfw.12306.cn; la variante 4B llega a 5/7 con autocorreccion visual, lo que indica que el 0.8B carece de capacidad de planificacion autonoma en dominios no vistos.
- En flujos de formulario en bucle cerrado solo alcanza 2/8 (60,8 % de progreso), inferior a Qwen3.5-4B sin post-entrenar (6/8) y a FlashCUA-4B (8/8).
- Ausencia total de cadena de razonamiento en la salida (zero-CoT): el modelo no explica sus decisiones, complica la depuracion y no es adecuado para tareas que requieran planificacion explicita.
- Especializado en GUI: no esta pensado para QA general, matematicas, codigo ni generacion de texto abierta; su rendimiento fuera del ambito GUI no esta evaluado y previsiblemente sera bajo.
- Idiomas soportados: solo chino e ingles. No hay evaluacion de prompting en castellano ni de pantallas con texto en otros idiomas.
- Riesgo de alucinacion de coordenadas ante capturas fuera de la resolucion de entrenamiento (1280x736) o con elementos visuales atipicos.
- Sesgos potenciales derivados del dataset curado manualmente; no hay analisis publicado de sesgos.
- No se declara longitud de contexto; las aplicaciones multi-paso dependen de reinyectar la imagen en cada paso.
- Licencia Apache 2.0: uso comercial permitido, con obligacion de mantener el aviso de licencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante Apple Silicon MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Modelo hermano 2B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Modelo hermano 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
