# MATLOWAI/kvdeck-world-memory-mainodes

## Resumen

KVDeck World Memory & `ComfyUI-MAINodes` v4 es un conjunto de nodos personalizados y utilidades de inferencia para **MiniMax-H3** (modelo de generacion de video por difusion) que anaden memoria persistente de escena entre planos (*cross-shot world memory*) y re-tomas quirurgicas intra-clip (*surgical re-takes*). Lo desarrolla MATLOWAI y se distribuye en el repositorio de Hugging Face `MATLOWAI/kvdeck-world-memory-mainodes` con licencia Apache-2.0, como parte del ecosistema `matlowai/KVDeck`, `matlowai/hyperflare-inference` y `matlowai/ComfyUI-MAINodes`.

El problema que aborda es conocido en generacion de video: los modelos de difusion olvidan una habitacion en cuanto la camara sale de ella, "resucitan" objetos eliminados sobre la mesa y obligan a un re-roll completo de la escena cuando se quiere cambiar un solo gesto. La propuesta combina un *tap* de saliencia interna de atencion (`Q_video x K_text`, 73,5 KB en CPU, sin mascaras manuales ni segmentadores externos) con *bricks* de memoria que fijan la geometria estatica de la sala y dejan libres los sujetos en movimiento.

Los datos publicados por el autor son cifras autocontenidas: no es un modelo de pesos nuevo, sino un *wrapper* de inferencia sobre MiniMax-H3. No se declara numero de parametros, contexto ni idiomas; el tamano del repo es de 0,1 GB y el pipeline no esta disponible. Se marca explicitamente como *Alpha / Research Preview* y solo verificado en GPUs SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo de pesos; es un conjunto de nodos de inferencia que opera sobre la cache KV y la atencion de MiniMax-H3 (video diffusion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (componentes asociados, MIT segun la model card) |
| Formato de pesos | No aplica / no disponible; repositorio de codigo y assets (MP4, PNG), libreria `custom` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de una capa de control sobre la inferencia de MiniMax-H3. Los nodos principales son `MAINodes_H3XAttnSalienceTap`, `MAINodes_H3DynamicRoomBrick` y `MAINodes_H3SurgicalRetake`, mas un modulo de matematicas puras sin torch (`h3_surgical_retake_math.py`). El *tap* extrae un mapa de saliencia de 73,5 KB a partir del producto `Q_video × K_text` de la atencion interna, lo que permite separar pixeles estaticos de sujetos en movimiento sin segmentadores externos ni cajas delimitadoras.

La memoria de sala se implanta mediante una llave frontal (*front-only keystone*) y un *auto-shear* `log(w)` en el paso 0: los pixeles de sala estatica reciben `w = 1.00` y los sujetos en movimiento `w = 0.01` con un sesgo de `-4.605` en el logit. La re-toma quirurgica v4 incorpora un *pruner* de componentes conectados satelite (reduccion del area de mascara ruidosa entre 25,5 % y 27,8 %), una mascara suavizada `M_soft` con *feathering* y una cache KV de sala auto-fijada (*self-pinned*). La model card indica que no hay reentrenamiento y que la inferencia se ejecuta en `threading.RLock()` con 28/28 tests `pytest -W error` pasando sin avisos.

## Capacidades

- Memoria persistente de escena entre planos (*cross-shot world memory*): salir de una sala, visitar otro entorno y volver encontrando la geometria intacta.
- Fijacion de geometria estatica con `SSIM 0.2224 → 0.8083` (`3,63×` mas apretado) bajo cambios radicales de iluminacion y `0 px` de "ghost respawns".
- Movimiento libre de sujetos y movimiento de objetos recogidos que permanecen ausentes al volver a la escena.
- Re-toma quirurgica intra-clip: reescritura de una accion o prop en medio de un clip ya generado, con bloqueo causal del VAE en los fotogramas iniciales (`SSIM_pre = 1.0000`).
- Bloqueo de fondo fuera de mascara con `Room_SSIM_out = 0.9990–0.9998`.
- Selectividad quirurgica de `63,05×–82,17×` y poda de mascara por componentes conectados.
- Aceleracion real de reloj de `1,45×–1,57×` frente al re-roll completo.
- Operacion por defecto sin mascaras manuales ni segmentadores externos.
- Etiquetas think: no mencionadas en la informacion disponible.
- Compatibilidad con ComfyUI mediante nodos (*10/10 nodes*), con integracion versionada `kvdeck-text-bricks @ aeb0df4`.
- Capacidades de vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de video narrativo con continuidad de escenario: usar el patron A→B→A (por ejemplo, Observatorio→Invernadero→Observatorio) para mantener paredes, engranajes y mesa intactos al regresar, apoyandose en `MAINodes_H3XAttnSalienceTap` y `MAINodes_H3DynamicRoomBrick` con saliencia en CPU de 73,5 KB.
- Evitar "ghost respawns" de objetos recogidos: el *auto-shear* con `log(w)` en el paso 0 asigna `w = 0.01` y `-4.605` de sesgo al objeto tomado, de modo que un orbe extraido sigue ausente al volver a la sala (`0 px` de fantasma).
- Edicion puntual de una accion en un clip ya renderizado: aplicar `MAINodes_H3SurgicalRetake` para reescribir un gesto o cambiar un prop sin re-renderizar toda la toma, gracias al bloqueo causal `SSIM_pre = 1.0000` en los fotogramas 0–55.
- Iteracion de look-development en produccion: cambiar la apariencia de un prop intermedio manteniendo el fondo con `Room_SSIM_out = 0.9990–0.9998`, reduciendo el coste artistico de cada version.
- Pipelines en ComfyUI: instalar el paquete de nodos y encadenar *tap*, *brick* y *surgical retake* en grafos existentes de MiniMax-H3, con overhead de patch inferior a 2,6 ms reportado.
- Investigacion sobre control de cache KV en difusion de video: el repo incluye `h3_surgical_retake_math.py` sin dependencia de torch, lo que permite reproducir la matematica de *shear* y *self-pinned KV* en entornos de validacion.
- Reduccion de coste en re-renders comparada con una linea base de *full re-roll* `Ref2V Room-Ref`: la model card reporta `1,54×` de aceleracion y reducciones de deriva de sala de `88×` (Greenhouse) y `37,7×` (Observatory) frente a esa linea base.
- Verificacion de calidad en entornos de desarrollo con GPUs Blackwell SM120 (RTX PRO 6000 96 GiB o RTX 5090 32 GiB), unico escenario validado por el autor.

## Benchmarks y rendimiento

Las metricas provienen de pruebas del propio autor sobre clips de ejemplo, no de benchmarks estandarizados como MMLU o HumanEval.

| Metrica | Resultado reportado | Contexto |
|---|---|---|
| SSIM de sala estaticas | `0.2224 → 0.8083` (`3,63×`) | Cambios radicales de iluminacion, linea base de contexto deslizante vs `wide_lock_free_subject` |
| Objetos fantasma | `0 px` | Objeto tomado (orbe esmeralda) tras volver a la sala |
| Overhead de patch | `< 2,6 ms` | Sujetos en movimiento con `MAINodes_H3DynamicRoomBrick` |
| Bloqueo de apertura en re-toma | `SSIM_pre = 1.0000` | Fotogramas `f = 0..55`, bloqueo causal VAE |
| Bloqueo de fondo en re-toma | `Room_SSIM_out = 0.9990–0.9998` | Fuera de mascara |
| Selectividad quirurgica | `63,05×–82,17×` | `MAINodes_H3SurgicalRetake` v4 |
| Poda de mascara por componentes satelite | `-25,5 %` a `-27,8 %` | Pruner de componentes conectados |
| Aceleracion de re-toma | `1,45×–1,57×` | Frente a re-roll completo |
| Comparativa Greenhouse vs `Ref2V Room-Ref Full Re-Roll` | `88×↓` deriva de sala, `77,01×` selectividad, `1,54×` mas rapido | Linea base "Fair Creator Baseline" |
| Comparativa Observatory vs misma linea base | `37,7×↓` deriva de sala, `71,41×` selectividad | Linea base "Fair Creator Baseline" |
| Saliencia en CPU | `73,5 KB` | Mapa `Q_video × K_text`; `95,5%` de pixeles estaticos bloqueados con `w = 1.00` |
| Tests | `28/28` `pytest -W error`, `0` avisos | Repo `ComfyUI-MAINodes @ aeb0df4`, `10/10` nodos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base MiniMax-H3 y de la resolucion/duracion del clip; el repo ocupa 0,1 GB).
- GPUs verificadas por el autor: SM120 Blackwell, concretamente RTX PRO 6000 de 96 GiB y RTX 5090 de 32 GiB.
- Otras GPUs: la model card indica que las GPUs no SM120 son "community-testable / unverified by us yet".
- Cabe en consumer GPU: el autor solo confirma la RTX 5090 (32 GiB) dentro de las SM120; no hay datos de tarjetas de gama inferior.
- Despliegue: nodos de ComfyUI (`matlowai/ComfyUI-MAINodes`, rama `kvdeck-text-bricks @ aeb0df4`) sobre MiniMax-H3; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el modulo `h3_surgical_retake_math.py` no requiere torch.
- Latencia y throughput: el unico dato es el overhead de patch `< 2,6 ms` y la aceleracion de re-toma `1,45×–1,57×`; no se publica throughput en fotogramas por segundo ni latencia end-to-end.
- Memoria auxiliar: el mapa de saliencia ocupa `73,5 KB` en CPU.

## Comparativa con modelos similares

| Aspecto | KVDeck World Memory + MAINodes v4 (sobre MiniMax-H3) | Linea base `Ref2V Room-Ref Full Re-Roll` | Linea base de contexto deslizante |
|---|---|---|---|
| Enfoque | Memoria KV persistente + re-toma quirurgica con zero-mask | Re-roll completo con referencia de sala | Ventana de contexto deslizante |
| Deriva de sala (Greenhouse) | `88×↓` frente a Ref2V | Referencia | `SSIM 0.2224` |
| Deriva de sala (Observatory) | `37,7×↓` frente a Ref2V | Referencia | `SSIM 0.2224` |
| Selectividad | `63,05×–82,17×` | `77,01×` y `71,41×` por debajo | No disponible |
| Velocidad | `1,45×–1,57×` mas rapido que re-roll | Referencia | No disponible |
| Bloqueo de fondos | `Room_SSIM_out = 0.9990–0.9998` | No disponible | No disponible |
| Licencia | Apache-2.0 / MIT | No disponible | No disponible |
| Parametros y contexto | No disponible | No disponible | No disponible |

En la informacion disponible no se identifican otros modelos comparables de la misma categoria con especificaciones de parametros o contexto; la comparativa se limita a las lineas base evaluadas por el propio autor.

## Limitaciones y advertencias

- Estado del proyecto: *Alpha / Research Preview*, sin garantias de estabilidad ni de compatibilidad entre versiones (referencias a commits concretos `a2a6e9f`, `bac220a1` y `aeb0df4`).
- Soporte de hardware restringido: solo verificado en SM120 Blackwell; no se garantiza funcionamiento en Ampere, Ada ni otras arquitecturas, y el autor lo declara no verificado.
- Dependencia de MiniMax-H3 y de ComfyUI: los nodos operan sobre la cache KV y la atencion del modelo base; no son un modelo autonomo y no pueden evaluarse fuera de ese pipeline.
- Datos ausentes: no se publican parametros, contexto, cuantizaciones, idiomas ni resultados en benchmarks estandarizados.
- Riesgo de alucinacion: no se aportan mediciones de alucinacion textual ni de fidelidad semantica; las metricas son de similitud estructural (SSIM) y selectividad de mascara sobre clips propios, por lo que pueden no extrapolarse a otras distribuciones.
- Sesgos conocidos: no se documentan analisis de sesgos demograficos, culturales o esteticos.
- Metricas autocontenidas: todas las cifras provienen del autor sobre clips de ejemplo (Observatory, Greenhouse) y no de evaluaciones independientes.
- Restricciones de licencia: Apache-2.0 (y MIT en componentes asociados), permisiva para uso comercial, pero debe revisarse la licencia del modelo base MiniMax-H3, no detallada en la model card.
- Caveat de produccion: al ser un preview con 0 descargas y 0 likes en el momento de la consulta, la madurez del codigo y el soporte de la comunidad no esta contrastada.
- Contenido del repositorio (0,1 GB): incluye videos MP4 de demostracion y mapas PNG; el tamano no corresponde a pesos de un modelo.
- Etiquetas think: no se mencionan en la documentacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes
- Nodos de ComfyUI (rama `kvdeck-text-bricks`): https://github.com/matlowai/ComfyUI-MAINodes/tree/kvdeck-text-bricks
- Proyecto KVDeck: https://github.com/matlowai/KVDeck
- hyperflare-inference: https://github.com/matlowai/hyperflare-inference
- Video de demostracion (memoria entre planos, Observatorio): https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes/resolve/main/assets/w2l_v4_part_b_penguin_observatory_1x2_discord20mb_av.mp4
- Mapa de saliencia de atencion interna: https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes/resolve/main/assets/xattn_salience_observatory.png
- Video comparativo Greenhouse (Ref2V vs re-toma quirurgica): https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes/resolve/main/assets/partB_greenhouse_fair_ref2v_vs_surgical_1x3_discord20mb_av.mp4
