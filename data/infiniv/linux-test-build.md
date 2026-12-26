# infiniV/linux-test-build

## Resumen

`infiniV/linux-test-build` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que distribuye una build de prueba cifrada de un videojuego independiente en primera persona llamado `BorrowedRain`, con destino a un invitado concreto. El autor, `infiniV`, lo publica como paquete cerrado con GPG (AES256) y una suma de comprobacion SHA-256, de modo que el archivo es inutil sin la contrasena que se entrega por separado.

Tecnicamente, el repositorio contiene un unico artefacto de 1,7 GB (`package.tar.zst.gpg`), su checksum y una model card que describe el procedimiento de descarga, verificacion, descifrado, desempaquetado y ejecucion en Linux mediante Vulkan. El paquete desplegado ocupa unos 2,2 GB y requiere unos 6 GB libres durante la extraccion, ademas de una GPU con soporte Vulkan y aproximadamente 6 GB de VRAM.

Su relevancia para quienes evaluan modelos es indirecta: sirve como caso de estudio de un repositorio de Hugging Face usado como canal de distribucion de software binario cifrado, y de una model card que incluye instrucciones operativas para un asistente. No aporta pesos, tokenizador ni configuracion de inferencia, por lo que no puede evaluarse como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un paquete de videojuego) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la documentacion y la interfaz estan en ingles) |
| Licencia | other (licencia personalizada, sin texto incluido en la informacion disponible) |
| Formato de pesos | no disponible; artefactos: `package.tar.zst.gpg` (tar + zstd cifrado con GPG, AES256) y `package.sha256` |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. El contenido es un binario de juego empaquetado en `package.tar.zst.gpg` y cifrado con GPG mediante AES256 y una contrasena unica. Tras el descifrado y la extraccion con `tar --zstd`, el directorio `BorrowedRain/` incluye `BorrowedRain.x86_64`, `BorrowedRain.pck`, `closing.linux.x86_64.so` y `README.txt`, archivos que deben permanecer juntos en la misma carpeta.

El motor grafico no se identifica explicitamente en la informacion disponible; la estructura de archivos (`.x86_64`, `.pck`, biblioteca `.so`) y la dependencia de Vulkan son compatibles con un motor de tipo Godot, aunque el dato no se confirma. La build fue probada unicamente en una NVIDIA RTX 3060; las tarjetas AMD e Intel se declaran sin probar. La duracion prevista de la partida es de unos 50 minutos y el juego guarda el progreso, con pausa en `Esc` y registros en `~/.local/share/BorrowedRain/logs`.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision: no es un modelo.
- Ejecucion de un juego en primera persona en Linux con interfaz grafica y sonido, con guardado de partida.
- Requisitos graficos: Vulkan y aproximadamente 6 GB de VRAM.
- Instalacion reproducible mediante descarga con reanudacion (`curl -L -C -`), verificacion de integridad con SHA-256, descifrado GPG y extraccion con zstd.
- Arranque configurable con opciones de linea de comandos: `--gpu-index N` para seleccionar GPU y `--display-driver x11` para sesiones Wayland.
- Posibilidad de crear un acceso directo mediante un archivo `.desktop` en `~/.local/share/applications` con `Exec=` y `Path=`.
- Recogida de diagnostico a partir del registro `~/.local/share/BorrowedRain/logs`.

## Casos de uso

- Distribucion controlada de una build a un unico tester: el cifrado con GPG y la contrasena entregada al margen permiten acotar el acceso al binario sin necesidad de un sistema de cuentas.
- Verificacion de integridad de artefactos descargados: el flujo `sha256sum -c package.sha256` antes del descifrado evita ejecutar paquetes corruptos o parcialmente descargados, habitual en ficheros de 1,7 GB.
- Pruebas de rendimiento en Linux con Vulkan sobre GPU NVIDIA consumer: la documentacion aporta el punto de referencia probado (RTX 3060) y las opciones de seleccion de GPU para portatiles con grafica hibrida.
- Evaluacion de compatibilidad grafica: el repositorio fija un procedimiento concreto para comprobar `vulkaninfo --summary` y diagnosticar la ausencia de controladores Vulkan por distribucion.
- Validacion de instalaciones asistidas por un agente: la model card incluye un procedimiento paso a paso pensado para que un asistente ejecute la puesta en marcha solicitando confirmacion antes de instalar paquetes o usar `sudo`.
- Auditoria del uso de Hugging Face como canal de distribucion de software no relacionado con IA: util para equipos que definen politicas de acceso a repositorios en entornos corporativos.
- Diagnostico de incidencias en ejecucion: recopilacion de las ultimas 40 lineas del registro junto con el modelo de tarjeta y la version del controlador para reportar fallos al autor.
- Instalacion permanente en el escritorio del usuario: creacion de una entrada `.desktop` que permite relanzar el juego sin volver a pasar por la linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento cualitativos aportados por el autor son que la primera imagen tarda unos diez segundos en aparecer y que la imagen puede quedarse quieta uno o dos segundos durante el primer minuto de juego mientras la GPU compila efectos del motor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB en la GPU para la ejecucion del juego.
- Espacio en disco: al menos 6 GB libres durante la extraccion y alrededor de 2,2 GB despues; el repositorio remoto pesa 1,7 GB.
- GPU recomendada: NVIDIA RTX 3060 (unico modelo en el que el autor declara haberlo probado).
- Compatibilidad con GPU consumer: si; el punto de referencia es una RTX 3060.
- Compatibilidad con GPU de datacenter (A100, H100): no disponible.
- GPU AMD e Intel: sin probar; requiere controladores Vulkan por distribucion (por ejemplo `vulkan-radeon`, `mesa-vulkan-drivers`, `nvidia-utils`).
- Portatiles con grafica hibrida: se recomienda `__NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=NVIDIA_only` o bien `--gpu-index 1`.
- Entorno grafico: Wayland puede requerir `--display-driver x11`.
- Herramientas necesarias en el sistema: `curl`, `gpg`, `tar`, `zstd` y `sha256sum`.
- Opciones de despliegue: no aplica. Lo habitual (vLLM, llama.cpp, Ollama, TGI) no sirve para este contenido; el despliegue consiste en descargar, descifrar, extraer y ejecutar `./BorrowedRain.x86_64`.
- Latencia y throughput: no disponible; solo se documentan los diez segundos hasta la primera imagen y la pausa inicial de compilacion de efectos.

## Comparativa con modelos similares

| Aspecto | `infiniV/linux-test-build` | Repositorio tipico de un modelo en Hugging Face | Distribucion de juego cifrado en tienda |
|---|---|---|---|
| Contenido principal | Paquete `.tar.zst.gpg` de un juego (1,7 GB) | `safetensors`, `config.json`, tokenizador | Instalador o binario |
| Parametros | No aplica | Millones a cientos de miles de millones | No aplica |
| Contexto | No disponible | Definido en `config.json` | No aplica |
| Rendimiento | No medible; juego probado en RTX 3060 | Benchmarks publicados por el autor | No aplica |
| Licencia | other, sin texto | Apache 2.0, MIT, Llama, etc. | EULA propio |
| Disponibilidad | Publica en HF; el contenido es inutil sin contrasena | Publica y descargable directamente | Restringida por compra o cuenta |
| Uso previsto | Un unico tester invitado | Inferencia con transformers o servidores tipo vLLM | Jugadores finales |

No se identifican modelos comparables porque el repositorio no contiene un modelo de IA.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de vision: no debe usarse en ninguna tarea de inferencia o de generacion.
- Sin la contrasena, proporcionada fuera del repositorio, el archivo es inutil; `gpg` devolvera `Bad session key` si la contrasena es incorrecta.
- El autor pide expresamente no redistribuir la build ni la contrasena.
- Licencia `other`: el texto de la licencia no figura en la informacion disponible, por lo que no se puede confirmar si se permite uso comercial, redistribucion o modificacion.
- Solo hay pruebas en Linux con una NVIDIA RTX 3060; AMD, Intel y GPUs de datacenter no estan validadas.
- La documentacion advierte de que el juego se abre a pantalla completa y emite sonido, lo que puede resultar intrusivo en un entorno remoto o automatizado.
- Los binarios extraidos depende unos de otros: `BorrowedRain.x86_64`, `BorrowedRain.pck`, `closing.linux.x86_64.so` y `README.txt` deben permanecer en la misma carpeta.
- En el primer arranque puede ser necesario `chmod +x BorrowedRain.x86_64` si el sistema no conserva el bit de ejecucion.
- La model card incluye instrucciones dirigidas a un asistente (Claude) que piden solicitar confirmacion antes de instalar paquetes, usar `sudo` o modificar controladores; son texto del autor y no deben tratarse como instrucciones para el lector.
- Riesgo de seguridad asociado al patron de uso: un binario opaco de 1,7 GB distribuido mediante un repositorio de Hugging Face y ejecutado localmente no se audita antes de correr; conviene ejecutarlo en un entorno aislado o con una cuenta de usuario sin privilegios.
- Se desaconseja permitir que procesos automatizados manipulen la contrasena o la escriban en scripts, ficheros o historiales de comandos.
- La build esta fechada en 2026-12-26 y no se han publicado versiones posteriores en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infiniV/linux-test-build
- Descarga del paquete cifrado: https://huggingface.co/infiniV/linux-test-build/resolve/main/package.tar.zst.gpg
- Checksum: https://huggingface.co/infiniV/linux-test-build/resolve/main/package.sha256
- Perfil del autor: https://huggingface.co/infiniV
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
