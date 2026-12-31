# Ivlovric/OpenNR

## Resumen
OpenNR Diffuser (2D+0S Fast Focal) v1 es un difusor neuronal de un solo paso disenado para renderizado neuronal en tiempo real dentro de videojuegos de PC con DirectX 12. Lo desarrolla Ivlovric como parte del ecosistema OpenNR, un plugin abierto (compatible con OptiScaler o instalacion independiente) que permite ejecutar redes neuronales dentro del flujo de comandos de DirectX 12 del propio juego. El modelo deriva de un FLUX.2 Klein podado y destilado temporalmente, con 2 bloques dobles y 0 bloques simples, codificador y decodificador TAEF2 con saltos encoder-decoder con compuertas, entrada de historial temporal y atencion focal.

Su relevancia radica en que ofrece estilizado neuronal en tiempo real directamente sobre el render del juego, con seis estilos predefinidos (Game faithful, Realistic, Cinematic noir, Golden hour, Anime cel, Neon Cyberpunk) y una licencia MIT que permite usar y redistribuir el modelo libremente. El paquete de pesos ocupa aproximadamente 0,4 GB en el repositorio, con un peso principal de 320.864.256 bytes y un auxiliar de 40.792.832 bytes. No se proporcionan parametros totales ni activos, longitud de contexto ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusor neuronal derivado de FLUX.2 Klein podado y destilado temporalmente (2 bloques dobles, 0 bloques simples), con codificador/decodificador TAEF2 y atencion focal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion para imagen/video, no de lenguaje) |
| Tipos de cuantizacion | Pesos binarios (.bin) y formato propietario .linalg para DX12 LinAlg Matrix; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | .linalg (public/), weights_0.bin, weights_1.bin, weights_aux.bin, manifest.json, plan_diffuser.txt; shaders .cso para SM 6.10 y cs_6_2; estilos .kstyle |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 0,4 GB |
| Tamano de pesos_0.bin | 320.864.256 bytes |
| Tamano de pesos auxiliares | 40.792.832 bytes |
| Tamano por estilo (.kstyle) | 3.145.728 bytes |
| Resolucion de entrenamiento/validacion documentada | 384x384 (validacion); inferencia a 1920x1080 |
| Requisitos de ejecucion | DirectX 12 con Shader Model 6.10 LinAlg Matrix (dx::linalg); plugin OpenNR v1 |

## Arquitectura y entrenamiento
Se trata de un difusor de un solo paso (1-step) podado y destilado temporalmente a partir de FLUX.2 Klein. La red conserva 2 bloques dobles y ningun bloque simple, emplea un codificador y decodificador TAEF2 con saltos encoder-decoder con compuertas, incorpora una entrada de historial temporal para coherencia entre fotogramas y utiliza atencion focal. La salida final se empaqueta en el formato .linalg y se ejecuta mediante shaders compilados para Shader Model 6.10 y cs_6_2 sobre Intel, NVIDIA y AMD dentro del flujo de comandos de DirectX 12.

No se documentan en la informacion disponible el numero de tokens o fotogramas de entrenamiento, la composicion del dataset, ni si hubo ajuste por refuerzo (RLHF/DPO). Tampoco se detallan los algoritmos exactos de destilacion temporal mas alla de la descripcion del autor. La innovacion destacable es el diseno orientado a inferencia en tiempo real en GPU de consumo, con estilos aplicables mediante archivos .kstyle y una arquitectura reducida para encajar en el presupuesto de fotograma de un juego.

## Capacidades
- Estilizado neuronal de fotogramas renderizados en tiempo real dentro de juegos DirectX 12.
- Difusion de un solo paso, orientada a minimizar latencia por fotograma.
- Coherencia temporal mediante entrada de historial temporal (reduccion de parpadeo entre fotogramas).
- Seis estilos predefinidos intercambiables por archivo .kstyle: Game faithful, Realistic, Cinematic noir, Golden hour, Anime cel y Neon Cyberpunk.
- Ejecucion como red dentro del plugin OpenNR, tanto en modo OptiScaler como instalacion independiente.
- Soporte de shaders especificos para Intel, NVIDIA y AMD (cso/, cso_cs62/, cso_temporal/).
- No es un modelo de lenguaje: no tiene tool calling, agentes, razonamiento textual ni capacidades multilingues.

## Casos de uso
- Estilizado visual en tiempo real de un juego compatible con DirectX 12: el modelo transforma cada fotograma renderizado aplicando uno de los seis estilos, integr directamente en el flujo de comandos DX12 mediante el plugin OpenNR. Es adecuado porque el difusor de un paso y la entrada temporal estan disenados para mantener coherencia y latencia controlada.
- Modding visual y actualizacion estetica sin rehacer assets: permite cambiar el aspecto global del juego (cine negro, hora dorada, cel anime) seleccionando un archivo .kstyle, sin recompactar texturas ni recompilar el motor.
- Creacion de perfiles artisticos personalizados: al ser un sistema abierto con estilos empaquetados como .kstyle, un estudio o modder puede distribuir variantes estilisticas y evaluar su coste en milisegundos por fotograma.
- Investigacion en renderizado neuronal: el paquete incluye pesos, manifiesto y plan de ejecucion (manifest.json, plan_diffuser.txt), lo que facilita reproducir mediciones y experimentar con el motor de difusion del plugin.
- Integracion en herramientas de captura o replay: al ejecutarse sobre el render del juego, puede aplicarse a fotogramas capturados para generar vistas estilizadas de material de juego existente.
- Evaluacion de rendimiento en GPU de gama media y alta: los datos publicados a 360p, 540p, 720p y 1080p permiten decidir el nivel de resolucion de difusion adecuado para cada GPU antes de desplegarlo en un proyecto.

## Benchmarks y rendimiento
Tiempos medidos por el autor (tiempo de red difusor por fotograma procesado, DX12 SM 6.10 LinAlg Matrix):

| Resolucion del difusor | Intel Arc B580 | NVIDIA GeForce RTX 5090 |
|---|---:|---:|
| 360p | 29,54 ms | 13,6 ms |
| 540p | 68,48 ms | 21,7 ms |
| 720p | 129,17 ms | 36,7 ms |
| 1080p | 328,34 ms | 75,5 ms |

Notas de medicion: en la Intel Arc B580 la medicion es independiente, fuera del juego, con el motor de difusion del plugin OpenNR (mediana de 8 pasadas cronometradas tras 5 pasadas de calentamiento). En la NVIDIA GeForce RTX 5090 la medicion se realizo dentro del juego Hellblade.

Calidad (validacion a 384x384):

| Metrica | Valor |
|---|---:|
| PSNR | 16,87 dB |
| LPIPS | 0,296 |
| T-flicker | 2,154 |
| D-mutation | 0,192 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- GPU y controlador con soporte de DirectX 12 Shader Model 6.10 LinAlg Matrix (dx::linalg); sin esa capacidad el modelo no puede ejecutarse.
- VRAM estimada: no disponible de forma explicita; el paquete de pesos suma aproximadamente 362 MB (320.864.256 + 40.792.832 bytes) mas los estilos de 3.145.728 bytes cada uno, a lo que hay que anadir los buffers de activacion y el coste del propio juego.
- GPU recomendadas segun mediciones del autor: NVIDIA GeForce RTX 5090 (13,6 ms a 360p; 75,5 ms a 1080p en juego) e Intel Arc B580 (29,54 ms a 360p; 328,34 ms a 1080p fuera del juego).
- Cabe en GPU de consumo: si, aunque el presupuesto de fotograma solo es viable en resoluciones bajas de difusion con las GPU medidas; a 1080p el coste supera con holgura un fotograma a 60 fps en ambos casos.
- Opciones de despliegue: plugin OpenNR v1 en modo OptiScaler (carpeta `OptiScaler\custom\OpenNR\ffx\models`) o modo independiente (`OpenNR\models`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: los tiempos por fotograma de la tabla anterior son el unico dato disponible; no se publica throughput agregado ni latencia de extremo a extremo con el plugin completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenNR Diffuser (2D+0S Fast Focal) v1 | Difusor 1-step para renderizado en juego | no disponible | no aplica | 13,6-328,34 ms/fotograma segun GPU y resolucion; PSNR 16,87 dB a 384x384 | MIT | Hugging Face (Ivlovric/OpenNR) |
| Alternativas de difusion de imagen de un paso | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de renderizado neuronal en tiempo real | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto, rendimiento, licencia y disponibilidad en la misma categoria.

## Limitaciones y advertencias
- Requiere hardware y controlador con DirectX 12 Shader Model 6.10 LinAlg Matrix; en GPU sin esa caracteristica el modelo no es ejecutable.
- Coste por fotograma alto: a 1080p se miden 75,5 ms en una RTX 5090, lo que impide 60 fps con el difusor a esa resolucion; hay que reducir la resolucion del difusor o asumir menor tasa de refresco.
- Las mediciones de Intel Arc B580 se tomaron fuera del juego, por lo que no representan la latencia end-to-end en una escena real.
- La validacion de calidad se realizo a 384x384 (PSNR 16,87 dB, LPIPS 0,296, T-flicker 2,154, D-mutation 0,192); no hay datos publicados de calidad a 720p o 1080p.
- Riesgo de artefactos y parpadeo temporal en escenas con movimiento rapido o cambios de iluminacion, dado el diseno de un solo paso y el T-flicker reportado.
- No es un modelo de lenguaje: no soporta razonamiento textual, tool calling, agentes ni capacidades multilingues.
- Licencia MIT: permite uso comercial y redistribucion con atribucion y aviso de licencia; no se han documentado restricciones adicionales, pero conviene revisar el LICENSE del repositorio y las condiciones del propio plugin OpenNR.
- El autor publica el modelo con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.
- No se detalla la composicion del dataset de entrenamiento ni el origen de los datos, lo que limita evaluar sesgos en el estilizado.

## Enlaces
- Hugging Face: https://huggingface.co/Ivlovric/OpenNR
- GitHub del proyecto: https://github.com/ivlovric/OpenNR
- Sitio web: https://opennr-site.vercel.app
- Documentacion del difusor: https://opennr-site.vercel.app/diffuser
