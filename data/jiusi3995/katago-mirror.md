# jiusi3995/katago-mirror

## Resumen

`jiusi3995/katago-mirror` no es un modelo de lenguaje, sino un espejo de distribucion (mirror) de artefactos de KataGo, el motor de Go mas fuerte del ecosistema open source. El repositorio lo mantiene el usuario `jiusi3995` y sincroniza automaticamente, mediante GitHub Actions, las redes neuronales y los binarios oficiales publicados en `katagotraining.org` y en las releases de `lightvector/KataGo`. Su proposito es ofrecer descargas a maxima velocidad desde plataformas de computo en la nube en China (por ejemplo AutoDL) a traves de `hf-mirror.com`, sin necesidad de proxy.

El contenido actual incluye la red principal `kata1-tf3-b11c768-s12502M-d6619M.bin.gz` (249,9 MiB, SHA-256 prefijo `cfe9842343f4`), el peso de estilo humano `humansl.bin.gz`, un manifiesto JSON con nombres reales y hashes, y paquetes Linux x64 de KataGo v1.19.0 para varias combinaciones de CUDA/CuDNN (de CUDA 12.1 a CUDA 13.2), junto con el servidor `ikatago-server` y `frpc`.

Es relevante porque KataGo es la referencia abierta para analisis y entrenamiento de Go basado en redes neuronales, y este repositorio resuelve el problema practico de la distribucion de pesos y binarios en entornos con acceso restringido a los servidores oficiales. No es un modelo transformer de proposito general: es un motor de juego con red neuronal especifica del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de KataGo (familia `kata1`, formato TensorFlow `.bin.gz`); detalles de capas y operandos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el identificador `b11c768` sugiere 11 bloques y 768 canales, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (motor de Go; no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos en `bin.gz`; no se documentan variantes cuantizadas en el repositorio |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | `.bin.gz` (formato nativo de KataGo) mas `manifest.json` con metadatos y SHA-256 |

## Arquitectura y entrenamiento

KataGo emplea una red neuronal convolucional con residual blocks (familia `kata1`) que evalua posiciones de Go y produce politicas y valores, combinada con MCTS en el motor de busqueda. El repositorio no incluye la definicion de la arquitectura ni detalles de entrenamiento: solo distribuye los artefactos ya entrenados por el proyecto oficial. El identificador del peso actual (`b11c768-s12502M-d6619M`) indica el esquema de bloques/canales y las etapas de entrenamiento (self-play y datos de partidas), pero esos valores no se explican en la model card.

No se documentan en la informacion disponible detalles sobre composicion del dataset, numero de tokens (no aplica), RLHF/DPO (no aplica) ni innovaciones tecnicas concretas mas alla del propio motor KataGo. La red se distribuye sin modificaciones; el autor declara explicitamente que solo realiza una copia no modificada.

## Capacidades

- Analisis y evaluacion de posiciones de Go (politica y valor) mediante red neuronal.
- Busqueda con MCTS integrada en el motor KataGo, con soporte de configuracion de visitas y tiempo.
- Pesos de estilo humano (`humansl.bin.gz`) para imitar patrones de juego de jugadores humanos.
- Distribucion de binarios Linux x64 de KataGo v1.19.0 para CUDA 12.1, 12.5, 12.8 y 13.2, con CuDNN 8.9.7, 9.8.0 y 9.24.0.
- Componentes de servidor remoto: `ikatago-server` (v8.2.0-lw y v8.0.1) y `frpc` v0.72.1 para tunelizacion.
- Punto de descarga estable (`weights/latest.bin.gz`) apto para configuracion automatica via `custom_weight_url`.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Despliegue en plataformas de computo en la nube en China: usar `https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/weights/latest.bin.gz` como `custom_weight_url` para descargar la red principal sin proxy y a maxima velocidad.
- Analisis de partidas de Go en produccion: integrar el binario de KataGo v1.19.0 adecuado a la version de CUDA del entorno y evaluar posiciones con la red `kata1-tf3-b11c768-s12502M-d6619M` para generar comentarios y variantes.
- Entrenamiento y ajuste de bots de Go: descargar los pesos y el manifiesto con SHA-256 para verificar integridad antes de alimentar pipelines de self-play.
- Servidores de Go remotos: desplegar `ikatago-server` junto con `frpc` para exponer un motor KataGo a traves de tuneles y atender clientes de analisis.
- Investigacion sobre estilo humano: utilizar `humansl.bin.gz` para estudiar patrones de juego de jugadores humanos y comparar con la red principal.
- Reproducibilidad y auditoria de artefactos: consultar `manifest.json` para obtener nombres reales y hashes SHA-256 de cada peso y binario antes de fijar versiones en entornos de CI.
- Espejo interno de organizacion: replicar el repositorio en una infraestructura propia para servir pesos y binarios a equipos con acceso restringido a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del binario y de la configuracion de KataGo, no del repositorio.
- GPU recomendadas: no disponibles; el repositorio distribuye paquetes CUDA 12.1, 12.5, 12.8 y 13.2 para Linux x64.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; los binarios publicados son para Linux x64 con CUDA y CuDNN especificos.
- Opciones de despliegue: ejecucion directa del binario de KataGo v1.19.0, servidor remoto con `ikatago-server` (v8.2.0-lw o v8.0.1) y tunel con `frpc` v0.72.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| `jiusi3995/katago-mirror` | Espejo de pesos y binarios KataGo | MIT | Hugging Face (espejo) | Sincronizacion automatica desde fuentes oficiales; 1,0 GB de repositorio |
| KataGo oficial (`lightvector/KataGo` y `katagotraining.org`) | Motor y pesos originales | MIT (segun el proyecto) | GitHub Releases y katagotraining.org | Fuente upstream; acceso potencialmente lento desde segun que regiones |
| Otros motores de Go open source (por ejemplo Leela Zero) | Motor con red neuronal | No disponible en la informacion proporcionada | No disponible | No se dispone de datos comparativos en la informacion suministrada |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier evaluacion como LLM carece de sentido.
- El repositorio es un espejo no modificado; la responsabilidad de entrenamiento y calidad de los pesos recae en KataGo Training y la comunidad `lightvector/KataGo`.
- Los binarios distribuidos son exclusivamente para Linux x64; no hay paquetes para Windows, macOS ni ARM en la informacion disponible.
- Las versiones de CUDA/CuDNN deben coincidir con el entorno; una eleccion incorrecta provoca fallos de carga de librerias.
- La licencia MIT se declara en el repositorio, pero conviene verificar los terminos de los artefactos upstream antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa del espejo.
- La sincronizacion depende de GitHub Actions; si el flujo falla, los artefactos pueden quedar desactualizados respecto a las fuentes oficiales.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un motor de Go; no obstante, la red puede comportarse de forma suboptima en variantes de Go distintas a las configuradas por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/jiusi3995/katago-mirror
- Peso principal (enlace fijo): https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/weights/latest.bin.gz
- Manifiesto con hashes: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/manifest.json
- Peso HumanSL: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/weights/humansl.bin.gz
- Binario KataGo v1.19.0 CUDA 13.2: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/katago/katago-v1.19.0-cuda13.2-cudnn9.24.0-linux-x64.zip
- Binario KataGo v1.19.0 CUDA 12.8: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/katago/katago-v1.19.0-cuda12.8-cudnn9.8.0-linux-x64.zip
- Binario KataGo v1.19.0 CUDA 12.5 (CuDNN 8.9.7): https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/katago/katago-v1.19.0-cuda12.5-cudnn8.9.7-linux-x64.zip
- Binario KataGo v1.19.0 CUDA 12.5 (CuDNN 9.8.0): https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/katago/katago-v1.19.0-cuda12.5-cudnn9.8.0-linux-x64.zip
- Binario KataGo v1.19.0 CUDA 12.1 (CuDNN 8.9.7): https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/katago/katago-v1.19.0-cuda12.1-cudnn8.9.7-linux-x64.zip
- Binario KataGo v1.19.0 CUDA 12.1 (CuDNN 9.8.0): https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/katago/katago-v1.19.0-cuda12.1-cudnn9.8.0-linux-x64.zip
- ikatago-server v8.2.0-lw: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/ikatago-server/ikatago-server-8.2.0-lw-linux.zip
- ikatago-server v8.0.1: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/kk-relay/ikatago-server-8.0.1-linux.zip
- frpc v0.72.1: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/binaries/frpc/frp_0.72.1_linux_amd64.tar.gz
- Fuente upstream de pesos: https://katagotraining.org/
- Repositorio oficial del motor: https://github.com/lightvector/KataGo
