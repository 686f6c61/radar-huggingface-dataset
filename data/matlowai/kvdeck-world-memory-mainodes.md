# MATLOWAI/kvdeck-world-memory-mainodes

## Resumen

KVDeck World Memory & ComfyUI-MAINodes v4 es un conjunto de nodos personalizados para ComfyUI, desarrollado por MATLOWAI, que añade memoria de mundo entre planos y re-tomas quirurgicas intra-clip al modelo de generacion de video MiniMax-H3. El problema que resuelve es la perdida de coherencia espacial en modelos de difusion de video: cuando la camara abandona una habitacion, el modelo olvida su geometria y "resucita" objetos eliminados. La solucion propuesta inyecta saliencia de atencion interna sin mascaras manuales y fija el KV cache de la habitacion entre clips.

El paquete incluye dos mecanismos principales: `MAINodes_H3XAttnSalienceTap` junto con `MAINodes_H3DynamicRoomBrick` para memoria entre planos (lock de geometria 3,63x mas fuerte, SSIM 0,2224 a 0,8083, con 0 px de objetos fantasma), y `MAINodes_H3SurgicalRetake` (v4) para reescribir un instante concreto dentro de un clip ya generado, con bit-lock de los fotogramas iniciales (SSIM_pre = 1,0000), lock de fondo (Room_SSIM_out entre 0,9990 y 0,9998) y selectividad quirurgica de 63,05x a 82,17x.

Se trata de un preview de investigacion en estado alfa, con licencia Apache-2.0, verificado unicamente en GPUs SM120 Blackwell (RTX PRO 6000 de 96 GiB y RTX 5090 de 32 GiB). El repositorio ocupa 0,1 GB y no incluye pesos de modelo, sino codigo y nodos de integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal propio; es un conjunto de nodos de inferencia y manipulacion de KV cache sobre MiniMax-H3 (difusion de video) |
| Parametros totales | No disponible (el repo no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; el repo contiene codigo Python y nodos ComfyUI (tamano 0,1 GB) |

## Arquitectura y entrenamiento

El componente no entrena ningun modelo nuevo. Opera sobre MiniMax-H3 extrayendo un mapa de saliencia de atencion interna `Q_video x K_text` (73,5 KB en CPU) que identifica automaticamente el sujeto en movimiento y los objetos retirados, sin segmentadores externos ni bounding boxes. Con ese mapa se aplica un sesgo logit negativo (-4,605, equivalente a peso 0,01) a los pixeles dinamicos y se mantiene peso 1,00 en la geometria estatica de la habitacion, mediante un mecanismo denominado Step-0 log(w) Auto-Shear.

Para la re-toma quirurgica intra-clip, el nodo `MAINodes_H3SurgicalRetake` combina un podador de componentes conectados (que reduce entre un 25,5 % y un 27,8 % el area de mascara ruidosa), una mascara suavizada con feathering y un KV de habitacion auto-fijado. Los fotogramas de apertura (f=0..55) se fijan de forma causal a traves del VAE, logrando SSIM_pre = 1,0000, mientras el fondo fuera de mascara queda fijado con Room_SSIM_out entre 0,9990 y 0,9998. El paquete incluye una implementacion matematica pura sin torch (`h3_surgical_retake_math.py`) y una correccion de concurrencia con `threading.RLock()`.

## Capacidades

- Memoria de mundo entre planos: mantiene la geometria de una habitacion al salir, visitar otro escenario y volver a entrar.
- Eliminacion persistente de objetos: los objetos retirados no reaparecen ("0 px ghost orbs").
- Re-toma quirurgica intra-clip: reescribe una accion o prop en mitad de un clip ya generado.
- Bit-lock de fotogramas de apertura: los primeros fotogramas (f=0..55) permanecen identicos (SSIM_pre = 1,0000).
- Lock de fondo fuera de mascara: SSIM entre 0,9990 y 0,9998.
- Selectividad quirurgica: 63,05x a 82,17x sobre la region editada.
- Podado de satelites por componentes conectados: reduce el area de mascara ruidosa entre un 25,5 % y un 27,8 %.
- Aceleracion real de reloj de pared: 1,45x a 1,57x frente al re-roll completo.
- Integracion con ComfyUI mediante nodos (10/10 nodos, 28/28 tests `pytest -W error` sin avisos).
- Sin mascaras manuales ni modelos de segmentacion externos.
- Sin reentrenamiento.

## Casos de uso

- Continuidad de escenario en produccion de video: al generar una secuencia con varios planos, el nodo `MAINodes_H3XAttnSalienceTap` captura la saliencia de la habitacion A y `MAINodes_H3DynamicRoomBrick` la reinyecta al volver desde la habitacion B, manteniendo muros, engranajes y mesas intactos (SSIM 0,8083 frente a 0,2224 del baseline).
- Edicion de un instante concreto sin re-generar todo el clip: `MAINodes_H3SurgicalRetake` permite cambiar una accion o un prop a mitad de clip con bit-lock de los fotogramas iniciales y del fondo, evitando el coste de un re-roll completo (1,45x a 1,57x mas rapido).
- Correccion de "ghost respawns": cuando un objeto retirado reaparece por alucinacion del modelo de difusion, el sesgo logit de -4,605 lo elimina de forma persistente (0 px de orbes fantasma).
- Flujos de trabajo en ComfyUI para artistas y creadores: los 10 nodos se integran directamente en el grafo de ComfyUI, sin necesidad de segmentadores externos ni mascaras manuales, lo que reduce el tiempo de iteracion en pipelines de generacion de video.
- Comparativa y evaluacion de metodos de memoria: el paquete incluye pruebas visuales frente a un baseline "Fair Creator Baseline (Ref2V Room-Ref Full Re-Roll)", con metricas de deriva de habitacion (88x menor en Greenhouse, 37,7x menor en Observatory) y selectividad (77,01x y 71,41x respectivamente).
- Investigacion sobre atencion en modelos de difusion de video: el mapa de saliencia `Q_video x K_text` de 73,5 KB en CPU sirve como herramienta de analisis para estudiar que regiones atiende el modelo y como se puede manipular la atencion sin reentrenar.

## Benchmarks y rendimiento

| Metrica | Baseline (sliding-context / Ref2V Full Re-Roll) | KVDeck v4 | Mejora |
|---|---|---|---|
| SSIM de geometria de habitacion (Observatory) | 0,2224 | 0,8083 | 3,63x |
| Objetos fantasma | No disponible | 0 px | Eliminados |
| SSIM de fotogramas de apertura (f=0..55) | No disponible | 1,0000 | Bit-lock |
| Room_SSIM_out (fondo fuera de mascara) | No disponible | 0,9990–0,9998 | Lock |
| Selectividad quirurgica | No disponible | 63,05x–82,17x | — |
| Reduccion de area de mascara ruidosa | No disponible | -25,5 % a -27,8 % | — |
| Aceleracion de reloj de pared | 1,0x | 1,45x–1,57x | — |
| Deriva de habitacion (Greenhouse) | 1,0x | 88x menor | — |
| Selectividad (Greenhouse) | 1,0x | 77,01x | — |
| Deriva de habitacion (Observatory) | 1,0x | 37,7x menor | — |
| Selectividad (Observatory) | 1,0x | 71,41x | — |
| Overhead de parche | No disponible | < 2,6 ms | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base MiniMax-H3 sobre el que se aplique.
- GPUs verificadas por el autor: SM120 Blackwell, concretamente RTX PRO 6000 de 96 GiB y RTX 5090 de 32 GiB.
- GPUs no SM120: el autor indica que son "community-testable / unverified by us yet", es decir, no verificadas oficialmente.
- Opciones de despliegue: ComfyUI con los nodos de `matlowai/ComfyUI-MAINodes` (rama `kvdeck-text-bricks`, commit `aeb0df4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: el overhead de parche es inferior a 2,6 ms; la re-toma quirurgica ofrece una aceleracion de 1,45x a 1,57x frente al re-roll completo. No se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Memoria entre planos | Re-toma intra-clip | Mascaras manuales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KVDeck World Memory & MAINodes v4 | Nodos sobre MiniMax-H3 | Si (SSIM 0,8083) | Si (SSIM_pre 1,0000) | No | Apache-2.0 | Repo HF + GitHub |
| Sliding-context baseline | Baseline de inferencia | No (SSIM 0,2224) | No | No disponible | No disponible | Referencia en la model card |
| Fair Creator Baseline (Ref2V Room-Ref Full Re-Roll) | Baseline de referencia | Re-roll completo | No | No disponible | No disponible | Referencia en la model card |

No se han publicado comparativas frente a otros modelos de generacion de video con memoria de mundo en la informacion disponible.

## Limitaciones y advertencias

- Estado alfa / research preview: el propio autor lo etiqueta como "Alpha / Research Preview", por lo que la API y el comportamiento pueden cambiar.
- Verificacion limitada: solo probado en GPUs SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB); el resto de GPUs no estan verificadas oficialmente.
- Dependencia de MiniMax-H3: no es un modelo autonomo; requiere el modelo base de generacion de video MiniMax-H3 y ComfyUI.
- Sin datos de sesgo: no se proporciona informacion sobre sesgos del modelo base ni del mecanismo de saliencia.
- Riesgo de alucinacion: aunque el mecanismo reduce los "ghost respawns" a 0 px en los casos reportados, no se documenta el comportamiento en escenarios fuera de las pruebas (Observatory y Greenhouse).
- Idiomas: no disponible; el paquete no procesa texto multilingue de forma directa, sino atencion sobre video.
- Restricciones de licencia: Apache-2.0 para el paquete; el uso comercial depende tambien de la licencia del modelo base MiniMax-H3, no detallada aqui.
- Sin pesos en el repo: el tamano de 0,1 GB corresponde a codigo y assets, no a pesos; no se puede desplegar de forma aislada.
- Caveat de produccion: el autor no documenta latencia absoluta ni throughput en hardware distinto al SM120, y el baseline de comparacion es una referencia interna, no un benchmark publico independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes
- Repositorio ComfyUI-MAINodes (rama kvdeck-text-bricks): https://github.com/matlowai/ComfyUI-MAINodes/tree/kvdeck-text-bricks
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Repositorio hyperflare-inference: https://github.com/matlowai/hyperflare-inference
- Video de prueba (Observatory, 14,36 MiB): https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes/resolve/main/assets/w2l_v4_part_b_penguin_observatory_1x2_discord20mb_av.mp4
- Imagen del mapa de saliencia: https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes/resolve/main/assets/xattn_salience_observatory.png
- Video comparativa Greenhouse: https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes/resolve/main/assets/partB_greenhouse_fair_ref2v_vs_surgical_1x3_discord20mb_av.mp4
