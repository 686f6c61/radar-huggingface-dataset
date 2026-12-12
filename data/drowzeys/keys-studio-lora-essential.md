# drowzeys/keys-studio-lora-essential

## Resumen

`drowzeys/keys-studio-lora-essential` no es un modelo fundacional, sino un paquete de distribucion de adaptadores LoRA empaquetados para Imagination Studio, la aplicacion de generacion audiovisual de keys+Wasserman (antes Slate AI Studio) construida sobre el motor MiniMax H3. El repositorio agrupa las compilaciones que cargan los dos motores del Studio (Mac y DGX Spark) y actua como espejo de conveniencia de LoRAs creados por terceros, cada uno con su propia licencia y autoria documentada en un fichero `SOURCE.md` por carpeta.

El contenido abarca principalmente adaptadores de control de camara (movimiento, FPV, equirectangular 360, orbita), transformacion y morphing, edicion de personajes (intercambio, eliminacion de personas, habla facial natural), movimiento y accion, estilos artisticos y utilidades de postproceso. Algunos de estos LoRAs estan alojados y compilados; otros aparecen marcados como HOLD, es decir, referenciados pero sin build disponible.

El paquete esta pensado para la version 4.2.0 de Imagination Studio y su instalacion se realiza mediante el script `oneshot-essential-bundle.sh`. Su relevancia es practica: centraliza en un unico artefacto de 41,3 GB un conjunto curado de adaptadores para el motor MiniMax H3, evitando al usuario rastrear decenas de repositorios individuales con licencias y estados de compilacion heterogeneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; paquete de adaptadores LoRA para el motor MiniMax H3 (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (depende del modelo base MiniMax H3 y de cada LoRA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible a nivel de repositorio; cada LoRA tiene su propia licencia (H3 Community License, permisiva del autor, gated o sin licencia declarada) |
| Formato de pesos | No disponible (builds empaquetados en `.tar` para Mac y DGX Spark) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo entrenado desde cero, sino compilaciones de adaptadores LoRA (Low-Rank Adaptation) que se aplican sobre MiniMax H3, el modelo generativo propietario de MiniMax que sirve de motor al Studio. Cada adaptador modifica el comportamiento del modelo base en un dominio concreto: control de camara, morphing, edicion de personajes, fisica espacial, estilos visuales o reparacion de continuidad de movimiento.

No se proporcionan datos sobre el entrenamiento de los LoRAs (numero de pasos, dataset, tecnica de ajuste) ni sobre el modelo base MiniMax H3 (parametros, tokens de entrenamiento, composicion del dataset). La model card se limita a catalogar cada adaptador con su autor, pagina original, licencia y estado de build (mac, spark o HOLD). La innovacion destacable es operativa: el empaquetado dual para Apple Silicon (Mac) y NVIDIA DGX Spark, con un script de instalacion unico para la version 4.2.0 del Studio.

## Capacidades

- Control de camara: movimiento de camara, FPV montado en cabeza, proyeccion equirectangular 360 grados y orbita de 360 grados.
- Transformacion y morphing: transformaciones, turnaround de personajes y animacion por keyframes (este ultimo en estado HOLD).
- Edicion de personajes: intercambio de personaje, eliminacion de personas y habla facial natural sincronizada.
- Movimiento y accion: reparacion de continuidad de movimiento, combate cuerpo a cuerpo (Combat Base V2), combate con armas y fisica espacial.
- Estilos artisticos: slider de anime, lineart anime y estilo de animacion 3D (los tres en estado HOLD).
- Postproceso y acabado: reparacion de continuidad, habla facial natural y upscaler de video (HOLD).
- Efectos diversos: filtro VHS (VH5 Tape), accion de wushu y multiangulo de imagen (este ultimo para Qwen-Image 2.1, no para MiniMax H3, y en HOLD).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Produccion audiovisual con control de camara: aplicar los LoRAs de Camera Motion, 360 Orbit o Head-mounted FPV para generar planos con trayectorias de camara definidas sin reentrenar el modelo base, adecuado para storyboards y prevision de planos.
- Creacion de contenido 360 grados: usar Equirectangular 360 y 360 Orbit para generar material inmersivo destinado a visores VR o videos esfericos, donde la proyeccion correcta es critica.
- Edicion de personajes en postproduccion: emplear Character Swap y Person Remover para sustituir o eliminar figuras en secuencias generadas, reduciendo el coste de regrabar o recomponer escenas.
- Animacion de personajes con dialogo: combinar Natural Face Speech con Keyframe Animation (cuando este disponible) para sincronizar habla y gestos faciales en personajes generados, util en doblaje y localizacion.
- Efectos de accion y fisica: aplicar Combat Base V2, Weapon Combat y Spatial Physics para escenas de lucha y movimientos fisicamente plausibles en cortometrajes o videojuegos.
- Estilizado artistico rapido: usar Anime Slider y Lineart Anime para adaptar el estilo visual de una secuencia a estetica anime o linea clara sin reentrenar el modelo.
- Restauracion y acabado: el Video Upscaler LoRA y Motion Continuity Repair permiten mejorar resolucion y corregir saltos de continuidad en material ya generado.
- Instalacion desatendida en flotas: el script `oneshot-essential-bundle.sh` facilita desplegar el paquete completo en estaciones Mac y nodos DGX Spark de un estudio, homogeneizando versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base MiniMax H3 y del LoRA aplicado, no documentado en la model card.
- GPU recomendadas: los builds estan dirigidos a Apple Silicon (Mac) y a NVIDIA DGX Spark; no se especifican modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible; el repo no detalla requisitos minimos.
- Opciones de despliegue: Imagination Studio 4.2.0 con el script `oneshot-essential-bundle.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un motor de generacion audiovisual propietario).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 41,3 GB, lo que condiciona el espacio en disco necesario para el despliegue.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada paquetes comparables de LoRAs empaquetados para MiniMax H3 u otros motores audiovisuales con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo independiente: requiere Imagination Studio 4.2.0 y el motor MiniMax H3; no puede usarse de forma aislada.
- Licencias heterogeneas: cada LoRA tiene su propia licencia (H3 Community License, permisiva del autor, gated con aprobacion manual o sin licencia declarada); el uso comercial debe verificarse adaptador por adaptador.
- Adaptadores en estado HOLD: Keyframe Animation, Combat Base V2, Weapon Combat, Anime Slider, Lineart Anime, 3D Animation Style, Video Upscaler y Multiple Angles no tienen build disponible en este paquete.
- Multiple Angles esta entrenado para Qwen-Image 2.1, no para MiniMax H3, por lo que su inclusion es meramente referencial.
- Varios adaptadores carecen de licencia declarada (Motion Continuity Repair, Combat Base V2, Weapon Combat, Anime Slider), lo que genera incertidumbre legal para produccion.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al operar sobre un modelo generativo audiovisual, persisten los riesgos habituales de artefactos visuales, incoherencias temporales y sesgos del modelo base.
- Idiomas y contexto: no disponibles; no se especifica soporte multilingue ni longitud de contexto.
- Dependencia de version: el paquete esta fijado a la build r4 del 13 de octubre de 2026 y a Studio 4.2.0; actualizaciones del Studio pueden romper la compatibilidad.
- Ausencia de benchmarks: no hay metricas objetivas de calidad que permitan evaluar el rendimiento de los adaptadores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drowzeys/keys-studio-lora-essential
- Notas de version de Imagination Studio 4.2.0: https://github.com/drowzeys/Imagination-Studio-by-keys-Wasserman/releases/tag/v4.2.0
- Wasserman-80's Horror LoRA: https://github.com/wassermanproductions/wasserman-80s-horror-lora
- Camera Motion (Jojocodex): https://huggingface.co/Jojocodex/minimax-h3-Camera-Motion-lora
- Head-mounted FPV (neph1): https://huggingface.co/neph1/minimax_h3_headmounted_fpv_cam
- Equirectangular 360 (shamanic): https://huggingface.co/shamanic/minimax-h3-equi360-lora
- 360 Orbit (pablodawson): https://huggingface.co/pablodawson/MiniMax-H3-360-Orbit-LoRA
- Transformation (Ashmotv): https://huggingface.co/Ashmotv/transformation_lora
- Turnaround (matlod): https://huggingface.co/matlod/minimax-h3-turnaround
- Keyframe Animation (alvdansen): https://huggingface.co/alvdansen/h3-keyframe-animation
- Character Swap (Akatz Labs): https://huggingface.co/akatz-ai/MiniMax-H3-Character-Swap-LoRA
- Person Remover (Akatz Labs): https://huggingface.co/akatz-ai/MiniMax-H3-Person-Remover-LoRA
- Natural Face Speech (vpakarinen): https://huggingface.co/vpakarinen/natural-face-speech-h3-lora
- Motion Continuity Repair (JOKER141): https://huggingface.co/JOKER141/MiniMax-H3-General-Motion-Continuity-Repair
- Combat Base V2 (JOKER141): https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2
- Weapon Combat (JOKER141): https://huggingface.co/JOKER141/MiniMax-H3-Weapon-Combat-LoRA
- Spatial Physics (Jojocodex): https://huggingface.co/Jojocodex/minimax-h3-spatial-physics-lora
- Anime Slider (adf99): https://huggingface.co/adf99/H3_Ref2V_Anime_Slider_v1
- Lineart Anime (DiffSynth-Studio): https://huggingface.co/DiffSynth-Studio/MiniMax-H3-LoRA-LineartAnime
- 3D Animation Style (SOLRICKS): https://huggingface.co/SOLRICKS/3D-Animation-Style-MiniMax-H3
- Video Upscaler LoRA (dntpi): https://github.com/dntpi/ComfyUI-H3-Video-Upsampler
- VH5 Tape (KennethFal): https://huggingface.co/KennethFal/vh5tape-vhs-lora-minimax-h3
- Wushu Action (Jojocodex): https://huggingface.co/Jojocodex/minimax-h3-wushu-action-lora
- Multiple Angles (akhaliq, para Qwen-Image 2.1): https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA
