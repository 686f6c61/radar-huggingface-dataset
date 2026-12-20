# jiusi3995/katago-mirror

## Resumen

`jiusi3995/katago-mirror` no es un modelo de lenguaje, sino un repositorio espejo de los pesos neuronales y binarios de KataGo, el motor de Go (weiqi) de codigo abierto desarrollado por el proyecto KataGo Training y la comunidad `lightvector/KataGo`. El repositorio lo mantiene el usuario `jiusi3995` y se sincroniza automaticamente mediante GitHub Actions desde `katagotraining.org` y los GitHub Releases oficiales, con el objetivo de ofrecer descargas sin proxy a traves de `hf-mirror.com` para plataformas de computacion en la nube en China, como AutoDL.

El peso principal actual es `kata1-tf3-b11c768-s12652M-d6659M.bin.gz`, de 249,9 MiB, con SHA-256 que empieza por `cd572caa3b23`. El repositorio tambien incluye pesos HumanSL (estilo de juego humano), el manifiesto de metadatos y paquetes binarios de KataGo v1.19.0 para Linux x64 con distintas combinaciones de CUDA y cuDNN, ademas de `ikatago-server` y `frpc`.

Su relevancia es practica: permite obtener los pesos oficiales de KataGo y los binarios de inferencia desde una infraestructura accesible en regiones con acceso restringido a los servidores originales, sin modificar los artefactos. No se trata de un modelo entrenado por el autor del repositorio, sino de una distribucion de terceros con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de KataGo para Go (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de tablero de Go, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de juego de Go; no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `.bin.gz` (formato nativo de KataGo) |

Artefactos adicionales del repositorio:

| Artefacto | Version | Tamano / detalle |
|---|---|---|
| `weights/latest.bin.gz` | Peso principal actual | 249,9 MiB (enlace fijo) |
| `weights/humansl.bin.gz` | HumanSL | No disponible |
| `manifest.json` | Metadatos | Incluye nombre real del peso y SHA-256 |
| `katago-v1.19.0-*` | v1.19.0 | Binarios Linux x64 con CUDA 12.1/12.5/12.8/13.2 y cuDNN 8.9.7/9.8.0/9.24.0 |
| `ikatago-server` | v8.2.0-lw y v8.0.1 | Binarios Linux |
| `frp` | v0.72.1 | `frp_0.72.1_linux_amd64.tar.gz` |
| Tamano total del repo | No disponible | 0,7 GB |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Por el nombre del peso (`kata1-tf3-b11c768-s12652M-d6659M.bin.gz`) se puede inferir que pertenece a la familia `kata1` de KataGo, con identificadores que apuntan a configuracion de red y a conteos de muestras de entrenamiento, pero no se dispone de la descripcion tecnica de capas, bloques o mecanismo de atencion en los datos facilitados.

El entrenamiento corresponde al proyecto KataGo Training, no al autor del espejo. El repositorio solo distribuye los pesos sin modificaciones. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni procesos de ajuste como RLHF o DPO, que en cualquier caso no aplican a un motor de Go.

## Capacidades

- Evaluacion de posiciones de Go y seleccion de jugadas (policy y value).
- Busqueda guiada por red neuronal integrada en el motor KataGo.
- Pesos HumanSL para modelar estilos de juego humano.
- Distribucion de binarios de inferencia para Linux x64 con soporte CUDA/cuDNN.
- Sincronizacion automatica periodica con los origenes oficiales.
- No dispone de generacion de texto, codigo, vision ni tool calling.

## Casos de uso

- Despliegue de KataGo en plataformas cloud en China: usar `latest.bin.gz` y los binarios v1.19.0 desde `hf-mirror.com` para evitar descargas lentas o bloqueadas desde los servidores oficiales.
- Entrenamiento de jugadores y analisis de partidas: cargar el peso principal en KataGo para obtener evaluaciones y sugerencias de jugada en partidas propias.
- Investigacion sobre estilos humanos: emplear `humansl.bin.gz` para estudiar patrones de juego humano y comparar con el juego del motor.
- Integracion en servidores de partidas online: desplegar `ikatago-server` junto con los pesos para ofrecer analisis remoto a clientes.
- Automatizacion de pipelines de CI o scripts de evaluacion: usar `manifest.json` para verificar el SHA-256 del peso descargado antes de ejecutar inferencia.
- Reproducibilidad de entornos: fijar una version concreta de binario (por ejemplo CUDA 12.8) y el peso correspondiente para garantizar resultados consistentes entre maquinas.
- Acceso sin proxy en entornos corporativos o academicos: aprovechar los enlaces directos de `hf-mirror.com` para cumplir con politicas de red restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el peso principal ocupa 249,9 MiB en disco, por lo que la huella en memoria es reducida en comparacion con modelos de lenguaje.
- GPU recomendadas: no disponible; los binarios incluidos cubren CUDA 12.1, 12.5, 12.8 y 13.2, lo que sugiere compatibilidad con GPUs NVIDIA modernas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque el tamano del peso sugiere que puede ejecutarse en GPUs de gama media.
- Opciones de despliegue: binarios nativos de KataGo v1.19.0 para Linux x64, `ikatago-server` y `frpc` para tunelizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jiusi3995/katago-mirror` | Espejo de KataGo | 249,9 MiB (peso principal) | MIT | Hugging Face via `hf-mirror.com` |
| KataGo oficial (`lightvector/KataGo`) | Motor de Go | No disponible | MIT | GitHub Releases y `katagotraining.org` |
| Leela Zero | Motor de Go | No disponible | GPL-3.0 | GitHub |

La comparativa se limita a motores de Go de codigo abierto; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, codigo ni imagenes; cualquier uso fuera del ambito de Go no es aplicable.
- El repositorio es un espejo de terceros; la autenticidad depende de la sincronizacion automatica y de la verificacion del SHA-256 publicado en `manifest.json`.
- La licencia MIT cubre el repositorio, pero los pesos y binarios originales pertenecen a KataGo Training y a la comunidad `lightvector/KataGo`; conviene revisar sus terminos antes de uso comercial.
- No se dispone de informacion sobre sesgos, alucinaciones ni limitaciones de contexto porque no aplican a este tipo de modelo.
- Los binarios estan orientados a Linux x64; no se incluyen builds para Windows ni macOS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir calidad ni soporte de la comunidad.
- La fecha de creacion y actualizacion indicada (2026-12-20) debe tratarse con cautela; no se ha verificado la integridad de los artefactos mas alla del SHA-256 parcial mencionado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiusi3995/katago-mirror
- Peso principal (enlace fijo): https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/weights/latest.bin.gz
- Manifiesto de metadatos: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/manifest.json
- Pesos HumanSL: https://hf-mirror.com/jiusi3995/katago-mirror/resolve/main/weights/humansl.bin.gz
- KataGo Training (origen de pesos): https://katagotraining.org/
- Repositorio oficial de KataGo: https://github.com/lightvector/KataGo
