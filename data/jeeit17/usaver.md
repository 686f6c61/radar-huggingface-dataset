# jeeit17/usaver

## Resumen

U-SAVER es un conjunto de pesos LoRA publicados por el usuario jeeit17 sobre el modelo base LTX-2.3 22B (variante dev) de Lightricks. Segun la model card, corresponde al modelo presentado en el trabajo *Unified Stereo Audio-Video Generation and Re-rendering under Camera Motion*, orientado a la generacion conjunta de audio estereo y video, asi como a la re-renderizacion de video bajo movimiento de camara controlado. El repositorio no incluye el modelo base: solo distribuye los adaptadores y proyecciones entrenados.

El repositorio ocupa 0,8 GB e incluye dos etapas: una LoRA de rango 32 sobre la self-attention de video para re-renderizacion controlada por camara (etapa 1, formato ltx-trainer) y un checkpoint de la etapa 2 con LoRA de video, audio y video-a-audio, proyecciones de lectura de rayos de camara y una correccion aprendida de direccion a ILD (diferencia de nivel interaural). Por su naturaleza, es relevante para investigadores en generacion audiovisual y audio espacial, no como modelo autonomo.

No hay informacion disponible sobre numero de descargas reales, licencia propia, idiomas ni pipeline en la ficha de Hugging Face; la licencia aplicable es la del modelo base (LTX-2 Community License Agreement).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre LTX-2.3 22B (modelo base de video/audio de Lightricks) |
| Parametros totales | No disponible para los adaptadores; el modelo base tiene 22B |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors y .pt) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement (heredada del modelo base) |
| Formato de pesos | safetensors (etapa 1) y .pt (etapa 2) |

## Arquitectura y entrenamiento

U-SAVER no es un modelo completo, sino un conjunto de adaptadores de bajo rango (LoRA) y cabezales auxiliares montados sobre LTX-2.3 22B. La etapa 1 aplica una LoRA de rango 32 sobre las capas de self-attention de video, en formato ltx-trainer, para la tarea de re-renderizacion de video controlada por camara. La etapa 2, que es la evaluada en el articulo, anade LoRA para video, audio y video-a-audio, junto con proyecciones de lectura de rayos de camara y una correccion aprendida de direccion a ILD para la sintesis de audio estereo espacial.

La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion. El entrenamiento se realiza en dos fases mediante scripts del repositorio de codigo (prepare.sh descarga el base, train_stage2.sh lanza la segunda etapa). La generacion de audio estereo condicionada por la geometria de la escena y el movimiento de camara es la innovacion tecnica principal descrita.

## Capacidades

- Generacion de video condicionada por movimiento de camara (re-renderizacion, etapa 1).
- Generacion conjunta de video y audio estereo (etapa 2).
- Generacion de audio a partir de video (video-to-audio) mediante LoRA especifica.
- Control espacial del audio: proyecciones de rayos de camara y correccion direccion-ILD para audio binaural/estereo.
- Integracion con el ecosistema LTX-2.3 22B, heredando las capacidades del modelo base (no detalladas en la ficha).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Investigacion en generacion audiovisual conjunta: usar la etapa 2 para experimentos de sintesis simultanea de video y audio estereo y comparar con lineas base de audio espacial.
- Re-renderizacion de video con camara virtual: aplicar la LoRA de etapa 1 sobre LTX-2.3 para generar nuevas trayectorias de camara sobre una escena existente, util en previsualizacion y edicion.
- Audio binaural para contenido inmersivo: emplear la correccion direccion-ILD para producir audio estereo coherente con la posicion de las fuentes en la escena, aplicable a VR/AR y experiencias 360.
- Doblaje y postproduccion automatica: generar pistas de audio sincronizadas con video mediante la LoRA video-to-audio en flujos de prototipado.
- Reproduccion de resultados academicos: cargar el checkpoint step1800.pt y los scripts del repositorio para replicar las cifras del articulo.
- Experimentacion con adaptadores LoRA sobre LTX-2.3: reutilizar la infraestructura ltx-trainer y el script train_stage2.sh como base para nuevos adaptadores de audio/video.
- Prototipos de simulacion de camara y sonido: combinar rayos de camara y audio espacial para escenas sinteticas en investigacion de percepcion audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 0,8 GB, pero la inferencia requiere cargar el modelo base LTX-2.3 22B, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- Para un modelo de 22B en precision completa se necesitarian del orden de 44 GB de VRAM solo para pesos; con cuantizacion o descarga por capas la cifra seria menor, pero no hay datos oficiales en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada (por tamano del base, cabria esperar A100/H100 de 80 GB o configuraciones multi-GPU; no confirmado).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa scripts propios (prepare.sh, train_stage2.sh) y el formato ltx-trainer; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U-SAVER (LoRA sobre LTX-2.3 22B) | Adaptadores LoRA audio-video | Base 22B | No disponible | LTX-2 Community License | Hugging Face (jeeit17/usaver) |
| LTX-2.3 22B (Lightricks) | Modelo base video/audio | 22B | No disponible | LTX-2 Community License | Hugging Face (Lightricks/LTX-2.3) |
| Alternativas de generacion audio-video | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa solida es frente al propio modelo base: U-SAVER anade control de camara, audio estereo y correccion ILD sobre LTX-2.3, pero exige descargar el base por separado y hereda su licencia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar LTX-2.3 22B desde Lightricks/LTX-2.3 mediante scripts/prepare.sh.
- Licencia heredada: los pesos derivan de LTX-2.3 y estan sujetos al LTX-2 Community License Agreement, con posibles restricciones para uso comercial que deben revisarse en el texto de la licencia.
- Repositorio sin descargas ni likes registrados y con fecha de creacion futura en los metadatos (2026-12-19), lo que sugiere un proyecto de investigacion reciente o no contrastado.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni evaluacion independiente.
- El checkpoint de etapa 2 se distribuye en formato .pt (no safetensors), lo que implica riesgos de seguridad al cargarlo con pickle.
- No se documentan requisitos de hardware, latencia ni opciones de cuantizacion, lo que dificulta su uso en produccion.
- Al ser adaptadores de investigacion, la reproducibilidad depende de los scripts externos en github.com/jeeit17/usaver-code.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeeit17/usaver
- Modelo base LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Codigo: https://github.com/jeeit17/usaver-code
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
