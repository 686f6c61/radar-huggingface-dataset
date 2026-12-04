# Chinomoreno26A/reinpia-securedrop

## Resumen

REINPIA SecureDrop 1.0.0 no es un modelo de inteligencia artificial, sino un paquete de instaladores de una aplicación de escritorio para la transferencia segura de archivos y carpetas entre equipos. El repositorio de Hugging Face aloja los binarios compilados para Windows, macOS y Linux, junto con sus sumas de verificación SHA-256. Lo desarrolla la empresa mexicana REINPIA SAS de CV, con sede en Ciudad de México.

El producto resuelve un problema de infraestructura: enviar ficheros de una computadora a otra con doble cifrado de extremo a extremo y almacenarlos en una bóveda privada protegida por PIN. La página oficial de descarga está disponible en siete idiomas (español, inglés, portugués, francés, alemán, chino y japonés), lo que explica las etiquetas de idioma del repositorio.

Es relevante únicamente como distribución de software de escritorio: no contiene pesos de red neuronal, no expone una API de inferencia y no implementa ninguna arquitectura transformer, MoE o SSM. Cualquier evaluación como modelo de lenguaje carece de sentido, ya que el repositorio no incluye pipeline, tokenizador ni ficheros de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion de escritorio empaquetada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en, pt, fr, de, zh, ja (idiomas de la pagina oficial de descarga) |
| Licencia | reinpia-propietaria (license: other) |
| Formato de pesos | no aplica; el repo contiene binarios .exe, .zip, .AppImage y .deb |
| Tamano del repositorio | 0,6 GB |
| Version | 1.0.0 |
| Fecha de creacion | 2026-11-30 |
| Fecha de actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El contenido del repositorio son artefactos de compilacion de una aplicacion de escritorio multiplataforma: un instalador de Windows (87 MB), una version portable de Windows (118 MB), dos paquetes para macOS (99 MB para Apple Silicon M1-M4 y 104 MB para Intel), un AppImage de Linux (112 MB) y un paquete .deb para Ubuntu/Debian (78 MB).

La model card indica que la aplicacion implementa doble cifrado de extremo a extremo y una boveda privada protegida por PIN, pero no documenta los algoritmos criptograficos concretos, el modelo de amenaza, ni si el codigo fuente es auditable. No se describe ningun pipeline de entrenamiento, dataset, RLHF, DPO ni innovacion tecnica de IA.

## Capacidades

- Transferencia de archivos y carpetas entre dos computadoras con cifrado de extremo a extremo (segun la model card).
- Almacenamiento en una boveda privada que se abre con PIN desde la propia aplicacion.
- Distribucion multiplataforma: Windows 10/11, macOS (Apple Silicon e Intel) y Linux (AppImage y .deb).
- Interfaz localizada en siete idiomas segun la pagina oficial de descarga.
- Verificacion de integridad mediante sumas SHA-256 publicadas para cada binario.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues propias de un modelo de lenguaje.

## Casos de uso

- Intercambio de documentos entre dos estaciones de trabajo de una misma oficina: se instala la aplicacion en ambos equipos y se transfieren carpetas sin depender de servicios en la nube de terceros, segun el flujo descrito en la model card.
- Envio de ficheros sensibles entre portatil y sobremesa: la boveda protegida por PIN permite mantener los archivos recibidos bajo control local en lugar de en un almacenamiento remoto.
- Distribucion interna de paquetes de instalacion en entornos Windows: el instalador .exe y la version portable .zip cubren tanto despliegues gestionados como equipos sin permisos de administrador.
- Despliegue en parques heterogeneos: los binarios para Apple Silicon, Mac Intel, Linux AppImage y .deb permiten cubrir equipos mixtos con un unico producto.
- Verificacion de integridad en cadena de suministro: las sumas SHA-256 publicadas permiten comprobar que el binario descargado coincide con el distribuido por el fabricante antes de ejecutarlo.
- Uso en equipos aislados o con conectividad restringida: la version portable de Windows y el AppImage de Linux no requieren instalacion en el sistema, lo que facilita su ejecucion desde medios extraibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no existen metricas de MMLU, HumanEval, GSM8K ni equivalentes. Tampoco se documentan metricas de rendimiento de la aplicacion (velocidad de transferencia, latencia, throughput criptografico).

## Requisitos de hardware

- VRAM: no aplica; la aplicacion no ejecuta inferencia sobre GPU.
- GPU recomendadas: no aplica.
- CPU y RAM: no especificadas en la model card; el tamano de los binarios (78-118 MB) sugiere requisitos propios de una aplicacion de escritorio ligera, pero no se confirma.
- Sistemas operativos soportados: Windows 10/11, macOS con Apple Silicon (M1-M4) o Intel, Linux de 64 bits (AppImage y .deb para Ubuntu/Debian).
- Opciones de despliegue: instalacion directa del binario en cada equipo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No procede una comparativa con modelos de lenguaje. Como referencia de categoria (herramientas de transferencia de archivos cifrada de escritorio), no se dispone de datos verificables en la informacion proporcionada para comparar con alternativas como Syncthing, Magic Wormhole o Croc en cuanto a algoritmos criptograficos, licencia o rendimiento. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; el repositorio no contiene pesos, tokenizador ni pipeline de inferencia.
- Licencia propietaria (reinpia-propietaria): el uso, la redistribucion y la modificacion estan sujetos a los terminos del fabricante; no es codigo abierto.
- Model card sin documentacion tecnica: no se detallan los algoritmos de cifrado, el modelo de amenaza, la gestion de claves ni si el codigo ha sido auditado por terceros.
- Instrucciones de instalacion en macOS que requieren desactivar la cuarentena de Gatekeeper y aplicar una firma ad hoc (`xattr -cr` y `codesign --force --deep -s -`), lo que elimina las comprobaciones de notarizacion de Apple y debe tratarse con cautela.
- En Windows, el propio autor indica que puede aparecer el aviso "Windows protegio su PC" y pide ejecutar de todas formas; conviene verificar las sumas SHA-256 antes de proceder.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que impide validar la reputacion del paquete por uso de la comunidad.
- Riesgo de suplantacion: al tratarse de un binario ejecutable distribuido fuera de las tiendas oficiales de cada plataforma, la unica garantia de integridad es la comparacion del hash publicado.
- No se documentan sesgos, alucinaciones ni limitaciones de contexto o idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chinomoreno26A/reinpia-securedrop
- Pagina oficial de descarga: https://apps.reinpia.com.mx/securedrop/
- Instalador Windows: https://huggingface.co/Chinomoreno26A/reinpia-securedrop/resolve/main/REINPIA-SecureDrop-1.0.0-Windows-Setup.exe?download=true
- Windows portable: https://huggingface.co/Chinomoreno26A/reinpia-securedrop/resolve/main/REINPIA-SecureDrop-1.0.0-Windows-Portable.zip?download=true
- macOS Apple Silicon: https://huggingface.co/Chinomoreno26A/reinpia-securedrop/resolve/main/REINPIA-SecureDrop-1.0.0-Mac-AppleSilicon.zip?download=true
- macOS Intel: https://huggingface.co/Chinomoreno26A/reinpia-securedrop/resolve/main/REINPIA-SecureDrop-1.0.0-Mac-Intel.zip?download=true
- Linux AppImage: https://huggingface.co/Chinomoreno26A/reinpia-securedrop/resolve/main/REINPIA-SecureDrop-1.0.0-Linux.AppImage?download=true
- Linux .deb: https://huggingface.co/Chinomoreno26A/reinpia-securedrop/resolve/main/REINPIA-SecureDrop-1.0.0-Linux.deb?download=true
- Contacto del fabricante: adiaz@reinpia.com.mx
