# Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX es una cuantización GGUF de muy bajo bit de NemoChonk-Nano-95B-A7B-Uncensored, una versión sin rechazos (uncensored/abliterated) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de aproximadamente 98.500 millones de parámetros totales gestionado y publicado por el usuario Harsha001 con cuantizaciones propias basadas en ROCmFPX (ROCm/Vulkan) optimizadas para AMD Strix Halo (Radeon 8060S).

El objetivo del repo es doble: ofrecer una variante con las negativas del modelo base eliminadas mediante abliteración y, sobre todo, demostrar que un MoE de casi 100B puede comprimirse hasta unos 2 bits por peso en los expertos (27,3 GB) manteniendo calidad utilizable en tareas cortas, mientras que una segunda compilación Q4 (52,8 GB) preserva mucha más fidelidad para agentes de largo horizonte. Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño en hardware de consumo (un portátil con Strix Halo) y porque introduce un formato de cuantificación no compatible aún con llama.cpp estándar, LM Studio u Ollama.

El modelo es solo texto, está en fase de preview y no es una publicación oficial de Mistral; su licencia es la mistral-5-ecosystem-open-weight-license.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, base mistral |
| Parámetros totales | 98.492.769.808 aprox. (etiquetado como 95B en el nombre) |
| Parámetros activos | ~7B (según la convención A7B del nombre; dato exacto no disponible) |
| Longitud de contexto | Hasta 65.536 tokens (`-c 65536` en el quick start); máximo oficial no disponible |
| Tipos de cuantización | GGUF con cuantización propietaria ROCmFPX: `STRIX-ROCMIQ2_XXS` (~2 bits/peso en expertos, 27,3 GB) y `Q4_0_ROCMFP4_STRIX-ROCMFP4_FAST` (4 bits, 52,8 GB); imatrix |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license ("other") |
| Formato de pesos | GGUF (requiere ROCmFPX main desde 18-12-2026) |

## Arquitectura y entrenamiento

NemoChonk-Nano-95B-A7B-Preview es un modelo de mezcla de expertos de casi 98.500 millones de parámetros totales con una fracción de expertos activos de aproximadamente 7B por token, lo que permite un throughput muy superior al de un denso de tamaño equivalente. El repo no documenta la composición del dataset ni el proceso de entrenamiento del modelo base (no disponible); únicamente indica que es una versión "Preview" de Mistral y que la variante Uncensored proviene de OpenUncensored, mediante abliteración (eliminación de direcciones de rechazo en los pesos).

La innovación técnica de este repo es la capa de cuantificación ROCmFPX: una herramienta de cuantificación basada en ROCm/HV3002 con soporte de imatrix que produce builds GGUF altamente comprimidos y orientados a GPUs integradas AMD Strix Halo (gfx1151), compilada con backend Vulkan (`-DGGML_VULKAN=ON`) o HIP (`-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, o gfx1100 para RX 7900). El build de 27,3 GB almacena los expertos a unos 2 bits por peso y conserva el mismo token top en el 86,8 % de las posiciones de chat de agente frente al modelo completo; el build de 52,8 GB lo conserva en el 94,7 %. El modelo base también emplea un modo de razonamiento configurable (`high`/`max` thinking) gestionado mediante etiquetas think en el prompt.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (`--jinja`).
- Modo de razonamiento ("thinking") activable en niveles low/high/max, con trazas largas de pensamiento (6.000 a 9.500 tokens en las pruebas de generación de código).
- Generación de código y HTML/JS autónomo: en el test "pelican on a bicycle" produjo 4 páginas funcionales de 4 intentos.
- Tool calling y function calling vía plantilla Jinja del modelo.
- Automatización de escritorio mediante acciones discretas (clics, doble clic, menú contextual, arrastre, scroll, tecleo, edición, copiar/pegar, formularios, diálogos): 10 de 10 habilidades básicas superadas en el build de 27,3 GB.
- Agentes multi-paso y uso de herramientas en tareas acotadas; degradación marcada en tareas de hasta 200 acciones (21/100 en el build de 27,3 GB frente a 82/100 del modelo completo).
- Multilingüe en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Sin entrada de imagen: percepción de pantalla solo como lista de texto de elementos visibles.
- Variante sin rechazos (uncensored/abliterated): reduce las negativas del modelo base.

## Casos de uso

- Automatización de escritorio guiada por lista de accesos: dado que el modelo recibe la pantalla como texto estructurado, puede controlar aplicaciones de oficina (correo, hojas de cálculo, calendario) con acciones de ratón y teclado. Adecuado para tareas de 10-30 acciones; no para flujos de 200 pasos con el build de 27,3 GB.
- Generación de páginas HTML/JS autocontenidas: el build de 27,3 GB produjo 4 de 4 páginas animadas funcionales con 6.000-9.500 tokens por intento, útil para prototipado rápido y demos.
- Asistente conversacional multilingüe en local: 12 idiomas y contexto de 65.536 tokens permiten atender conversaciones largas en un portátil con Strix Halo sin nube.
- Agente con tool calling en entornos de ofimática: la plantilla Jinja del modelo y el soporte de function calling permiten encadenar herramientas; ideal para tareas acotadas como "redacta y envía un correo con este archivo".
- Evaluación de investigaciones sobre cuantización extrema de MoE: el repo publica comparativas directas entre el modelo completo y el build a ~2 bits, siendo un punto de referencia para estudiar cuánto aguanta la calidad en MoE comprimidos.
- Experimentación con modelos sin rechazos: útil para investigaciones sobre sesgos, censura y contenido inusual en entornos controlados y aislados, con la salvedad de sus implicaciones éticas y legales.
- Inferencia local de alto contexto en hardware de consumo: el build de 27,3 GB con `-c 65536` ofrece un modelo de ~100B ejecutable en una GPU integrada Radeon 8060S.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks académicos en la información disponible. El autor publica exclusivamente pruebas propias entre el modelo completo y el build de 27,3 GB:

| Prueba | Modelo completo | Build 27,3 GB | Notas |
|---|---|---|---|
| Pelican on a bicycle (4 intentos) | Página con mejor dibujo pero radios de rueda y pedaleo incorrectos | 4/4 páginas funcionales; 0/4 bucles de repetición; 6.000-9.500 tokens | Mismo prompt, sin sistema, `high` thinking |
| Habilidades básicas de escritorio (10) | 10/10 | 10/10 | Clic, doble clic, menú, drag, scroll, tipo, edición, copiar/pegar, formulario, diálogo |
| Tarea de facturas (hasta 200 acciones) | 82/100 | 21/100 | El build 27,3 GB pierde seguimiento en tareas largas |
| Coincidencia del token top con el modelo completo (chats de agente) | 100 % | 86,8 % | Build 52,8 GB: 94,7 % |

| Compilación | Tamaño | Punto fuerte | Coincidencia token top |
|---|---|---|---|
| STRIX-ROCMIQ2_XXS | 27,3 GB | velocidad y espacio para contexto | 86,8 % |
| STRIX-ROCMFP4_FAST | 52,8 GB | calidad | 94,7 % |

Velocidad medida: aproximadamente 45 tokens por segundo en un Strix Halo (Radeon 8060S, Vulkan, Windows) con el build de 27,3 GB en una respuesta de 2.460 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: 27,3 GB para el build `STRIX-ROCMIQ2_XXS` y 52,8 GB para `STRIX-ROCMFP4_FAST`, más espacio para la caché KV al usar 65.536 tokens de contexto.
- GPUs objetivo: Radeon 8060S integrada en Strix Halo (probada con Vulkan en Windows); también compilable para gfx1100 (RX 7900) con HIP; el autor no proporciona requisitos para A100/H100/RTX 4090.
- Cabe en GPU de consumo/portátil: sí, en un portátil con Strix Halo (memoria unificada), que es el escenario principal del autor.
- Despliegue: exclusivamente con el fork ROCmFPX (https://github.com/HV3002/ROCmFPX) compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`; llama-server del fork. No funciona con llama.cpp estándar, LM Studio ni Ollama.
- Rendimiento y latencia: ~45 tokens/s en Strix Halo con Vulkan para el build de 27,3 GB; el build de 52,8 GB solo se ha probado en CPU (sin cifras de throughput publicadas).
- Configuración recomendada: `-ngl 999 -fa on --jinja -c 65536 --temp 1.0 --top-p 1.0 --min-p 0.005 --top-k 0`. El autor advierte que con los valores por defecto de llama.cpp (min-p 0.05, top-k 40) el build de 27,3 GB tiende a repetirse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX | ~98,5B totales / ~7B activos | 65.536 en el quick start | mistral-5-ecosystem-open-weight-license | GGUF solo con fork ROCmFPX | Builds 27,3 GB y 52,8 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~98,5B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos completos del modelo base | Sin abliterar; mejor calidad en tareas largas (82 vs 21 en facturas) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Versión sin rechazos que sirve de base a esta cuantización |

No se dispone de datos comparativos frente a otros MoE de tamaño similar (por ejemplo DeepSeek o Qwen) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo "Preview" de Mistral; el autor indica que actualizará el repo si Mistral publica los pesos finales.
- Solo texto: no procesa imágenes ni audio; la automatización de escritorio se limita a descripciones textuales de la pantalla.
- Degradación severa del build de 27,3 GB en tareas de agente largas (21/100 frente a 82/100 en la tarea de facturas); para flujos de 200 pasos se recomienda el build de 52,8 GB o el modelo completo, aunque el de 52,8 GB aún no ha pasado esas pruebas.
- Riesgo de bucles de repetición si no se respetan las cuatro opciones de muestreo recomendadas (temperatura 1.0, top-p 1.0, min-p 0.005, top-k 0).
- Al estar abliterado (sin rechazos), puede generar contenido dañino, violento o ilegal con mayor facilidad; requiere moderación externa y uso responsable.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license, con condiciones específicas de uso; debe revisarse el archivo LICENSE.md antes de uso comercial.
- Dependencia de un fork no oficial (ROCmFPX): la inferencia no funciona con llama.cpp estándar, Ollama ni LM Studio, y requiere la versión main desde el 18 de diciembre de 2026.
- El autor no documenta sesgos, datos de entrenamiento ni tokens de preentrenamiento; el riesgo de alucinación no está cuantificado.
- No es una publicación oficial de Mistral y el repo tiene 0 likes y 14.878 descargas, por lo que el soporte comunitario es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de cuantización ROCmFPX: https://github.com/HV3002/ROCmFPX
- Variante sin rechazos de origen: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
