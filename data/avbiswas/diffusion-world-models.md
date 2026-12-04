# avbiswas/diffusion-world-models

## Resumen

Diffusion world models es una coleccion de modelos de video latente de pequeno tamano (20-30M de parametros) entrenados por el desarrollador independiente avbiswas sobre aproximadamente 47 minutos de gameplay propio del videojuego GTA 6. El objetivo no es generar video fotorrealista de proposito general, sino construir modelos de mundo (world models) que aprendan la dinamica de conduccion de un entorno concreto y permitan predecir futuros fotogramas condicionados por acciones del jugador.

Cada modelo es un transformer de difusion (diffusion-forcing transformer) basado en la clase `SkyReelsV2Transformer3DModel` de la libreria diffusers, configurada en tamano reducido, que opera sobre los latentes de un VAE convolucional pequeno (8,5M de parametros) que comprime fotogramas de 256x144 a latentes de 8x18x32, muestreados a 5 fps. La familia incluye variantes incondicionales con distinta memoria temporal (12 y 20 fotogramas), variantes con fotogramas objetivo reales como ancla o waypoints, y una variante condicionada por acciones (acelerador, freno, direccion y camara).

Su relevancia es fundamentalmente investigadora y educativa: demuestra que es posible entrenar world models de video con recursos modestos (el repositorio ocupa 0,8 GB) y publica pesos EMA en safetensors junto con el codigo de entrenamiento e inferencia. No obstante, se trata de un proyecto de nicho, sin descargas ni validacion externa, con licencia restrictiva por los derechos del material de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-forcing transformer (diffusers `SkyReelsV2Transformer3DModel`, configuracion tiny) sobre latentes de VAE convolucional |
| Parametros totales | 20M (`uncond`) o 30M (`long`, `long_ss`, `long_noss`, `anchor`, `multi`, `action`); VAE aparte de 8,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Memoria temporal de 12 fotogramas (1,6 s) en `uncond`; 20 fotogramas (3,2 s) en el resto; muestreo a 5 fps |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de video, no de texto) |
| Licencia | other (pesos compartidos para investigacion y educacion no comercial; gameplay © Rockstar Games) |
| Formato de pesos | safetensors (pesos EMA) + config.json por carpeta |

## Arquitectura y entrenamiento

La arquitectura combina un VAE convolucional que comprime cada fotograma de 256x144 a un latente de 8x18x32, y un transformer de difusion 3D (variante tiny de `SkyReelsV2Transformer3DModel`) que modela la distribucion de secuencias de latentes mediante diffusion forcing. Este esquema permite el rollout autoregresivo de fotogramas con memoria temporal fija: 12 fotogramas en `uncond` y 20 en el resto de variantes. El VAE se entrena con una combinacion de perdida LPIPS, L1 y una KL pequena.

El entrenamiento se realizo sobre aproximadamente 47 minutos de gameplay propio de conduccion en GTA 6, muestreado a 5 fps. La familia incluye ablaciones y refinamientos: `long_ss` aplica un fine-tune con scheduled sampling, mientras que `long_noss` es el control sin scheduled sampling; `anchor` concatena por canal un fotograma futuro real como objetivo; `multi` admite hasta tres fotogramas reales como waypoints junto con scheduled sampling; y `action` incorpora condicionamiento por acciones (acelerador con R2, freno con L2/X, direccion y camara). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de video de este tipo).

## Capacidades

- Generacion de video latente condicional e incondicional a corto plazo (ventanas de 1,6 a 3,2 segundos).
- Prediccion de futuros fotogramas en un entorno de conduccion (world modeling) a partir de contexto visual.
- Rollout autoregresivo con memoria temporal fija mediante diffusion forcing.
- Modelado condicionado por acciones discretas y continuas: acelerador, freno, direccion y camara.
- Condicionamiento por fotograma objetivo real (`anchor`) y por hasta tres waypoints (`multi`).
- Generacion de trayectorias de video con control de waypoints para planificacion visual.
- No dispone de capacidades de texto, codigo, matematicas, vision general, tool calling ni agentes multi-paso.
- Capacidades multilingues no aplicables (modelo puramente visual).

## Casos de uso

- Investigacion en world models: servir como banco de pruebas reproducible para estudiar diffusion forcing y scheduled sampling en video latente con recursos minimos (menos de 1 GB de pesos).
- Docencia en generacion de video: el codigo de entrenamiento e inferencia y las variantes con y sin scheduled sampling permiten ilustrar ablaciones y tecnicas de muestreo en un curso practico.
- Estudio de condicionamiento por acciones: el modelo `action` permite experimentar con control de conduccion (acelerador, freno, direccion) en un entorno simulado, util para investigar politicas de conduccion en simuladores.
- Planificacion visual con waypoints: el modelo `multi` admite hasta tres fotogramas reales como puntos de paso, lo que permite estudiar como el modelo interpola trayectorias entre estados objetivo.
- Prototipado de pipelines de video latente: el VAE de 8,5M y los latentes de 8x18x32 ofrecen un caso de estudio compacto para integrar difusion y VAE en pipelines propios con diffusers.
- Evaluacion de tecnicas de memoria temporal: comparar `uncond` (12 fotogramas) frente a `long` (20 fotogramas) para medir el efecto de la ventana de contexto en la coherencia del rollout.
- Reproduccion de experimentos: gracias a la publicacion de pesos EMA y config.json, otros investigadores pueden reproducir y extender los resultados sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los modelos de 20-30M de parametros en safetensors ocupan del orden de decenas a pocos cientos de MB, y el VAE anade 8,5M. Cabe holgadamente en cualquier GPU consumer con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien es viable en CPU para pruebas pequenas, aunque no se documentan latencias.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas.
- Opciones de despliegue: el repositorio oficial usa `uv` y el script `dit/rollout.py` con PyTorch y diffusers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion-world-models (`action`) | 30M (+8,5M VAE) | 20 fotogramas (3,2 s a 5 fps) | World model de video condicionado por acciones | other (no comercial) | Hugging Face, 0 descargas |
| diffusion-world-models (`uncond`) | 20M (+8,5M VAE) | 12 fotogramas (1,6 s a 5 fps) | World model de video incondicional | other (no comercial) | Hugging Face, 0 descargas |
| Alternativas de world models de video de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria y tamano en la documentacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre unos 47 minutos de gameplay de un unico videojuego y un unico estilo de conduccion; la generalizacion a otros entornos, condiciones de iluminacion o estilos de conduccion es muy limitada.
- Resolucion baja (256x144) y frecuencia de muestreo reducida (5 fps), insuficiente para produccion de video de calidad.
- Ventana de memoria corta (1,6-3,2 segundos); los rollouts largos pueden degradarse por acumulacion de errores.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir fotogramas fisicamente inconsistentes o artefactos en escenas no representadas en el entrenamiento.
- Licencia restrictiva: los pesos se comparten solo para investigacion y educacion no comercial, y el material de entrenamiento esta protegido por derechos de autor de Rockstar Games, lo que impide su uso comercial.
- Sin validacion externa: cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados ni evaluacion por terceros.
- No soporta texto, codigo ni tool calling; no es adecuado como modelo de lenguaje ni como agente.
- Sin informacion sobre cuantizacion, latencias o soporte en frameworks de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/avbiswas/diffusion-world-models
- Repositorio de codigo, entrenamiento e inferencia: https://github.com/avbiswas/diffusion-world-models
- Dataset: https://huggingface.co/datasets/avbiswas/diffusion-world-models
