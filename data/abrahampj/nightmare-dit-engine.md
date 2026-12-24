# AbrahamPJ/nightmare-dit-engine

## Resumen

Nightmare DiT engine es un paquete binario, no un modelo de lenguaje: distribuye `libdit_engine.so` y el archivo `dit-engine-abi106-tilecut.zip`, compilados en integración continua para la aplicacion movil Nightmare, que ejecuta generacion de imagen y video en el dispositivo en telefonos Snapdragon. El repositorio actua como espejo (segundo host) de la release publicada en GitHub, pensado para redes donde github.com no es accesible.

El motor se construye a partir de tres proyectos de terceros: xororz/local-dream (licencia CC BY-NC 4.0), stable-diffusion.cpp de happyyzy y ggml (MIT), con los parches propios que mantiene la aplicacion en `backend-patches/dit/`. Ademas, incluye copias literalmente identicas de los pesos `taew2_1.safetensors` y `taew2_2.safetensors` de madebyollin/taehv (MIT), usados por los modelos de video Wan.

Su relevancia es operativa y no tecnica: permite que la aplicacion descargue el motor incluso cuando el acceso a GitHub esta bloqueado, garantizando integridad por hash SHA-256. El repositorio pesa 2.4 GB y no contiene un modelo de lenguajes ni una red neuronal entrenada de forma propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor de inferencia en C/C++ sobre ggml y stable-diffusion.cpp; no se especifica la arquitectura de las redes soportadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende de stable-diffusion.cpp y ggml) |
| Idiomas soportados | no disponible |
| Licencia | mixta: CC BY-NC 4.0 (local-dream), MIT (stable-diffusion.cpp, ggml, taehv) y licencia "other"/mixed declarada en el repositorio; uso no comercial |
| Formato de pesos | safetensors (taew2_1.safetensors y taew2_2.safetensors); biblioteca compartida `.so` y archivo `.zip` para el motor |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un artefacto de compilacion distribuido: `libdit_engine.so` para Android (ABI 106) empaquetado como `dit-engine-abi106-tilecut.zip`. Se genera en CI a partir de local-dream (cadenas de difusion para imagen y video), stable-diffusion.cpp y la biblioteca ggml, con los parches del directorio `backend-patches/dit/` de la aplicacion Nightmare.

El unico contenido de pesos son dos ficheros safetensors copiados byte a byte de madebyollin/taehv (commit fa579a9), un decodificador/autoencoder temporal para los modelos de video Wan. No hay informacion sobre datos de entrenamiento, tokens, RLHF ni innovaciones tecnicas adicionales. El repositorio documenta el hash SHA-256 del zip (`43d6c7c91ab28ff222e6ecb1eba8bbebc57e0bf5ce88de3f5943ffa8a7177a02`) para verificar integridad.

## Capacidades

- Inferencia en dispositivo de modelos de difusion para imagen y video (DiT) en telefonos Snapdragon, a traves de la aplicacion Nightmare.
- Decodificacion temporal VAE (TAEHV) para modelos de video Wan mediante los safetensors incluidos.
- Descarga automatica del artefacto por la propia aplicacion; el usuario no necesita ninguna accion manual.
- Distribucion tolerante a bloqueos de GitHub, con verificacion por SHA-256 frente a la release oficial.
- Generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponibles en este repositorio.

## Casos de uso

- Instalacion en redes con GitHub bloqueado: la aplicacion Nightmare descarga `dit-engine-abi106-tilecut.zip` desde Hugging Face en lugar de la release de GitHub, con el mismo contenido verificable por hash.
- Verificacion de integridad de un binario de terceros: comparar el SHA-256 publicado con el del zip descargado antes de ejecutarlo en el dispositivo.
- Compilacion reproducible de un motor de difusion movil: usar como referencia de las combinaciones de versiones de xororz/local-dream, stable-diffusion.cpp y ggml, junto con los parches de `backend-patches/dit/`.
- Distribucion de decodificadores TAEHV para Wan: obtener los safetensors `taew2_1` y `taew2_2` en entornos sin acceso a GitHub para habilitar modelos de video Wan.
- Base para pruebas de inferencia on-device: integrar el `.so` en un entorno Android controlado para validar la carga de modelos de difusion en Snapdragon.
- Archivo de una release concreta de un motor: conservar una copia byte a byte de la release `dit-engine-abi106-tilecut` incluso si GitHub deja de estar disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: telefonos con SoC Snapdragon (según el propio README), ABI 106 de Android.
- VRAM estimada para inferencia: no disponible; depende del modelo de difusion cargado y no del motor.
- GPU recomendadas: no disponible para escritorio; el caso de uso documentado es GPU integrada Adreno en Snapdragon.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integracion en la aplicacion Nightmare (Android); no se documenta vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este artefacto).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 2.4 GB.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Nightmare DiT engine (este repositorio) | Motor binario `.so` + safetensors TAEHV | Mixta / no comercial | Hugging Face y GitHub | Espejo byte a byte de una release |
| xororz/local-dream | Motor de difusion on-device | CC BY-NC 4.0 | GitHub | Componente upstream principal |
| stable-diffusion.cpp (happyyzy) | Implementacion en C++ sobre ggml | MIT | GitHub | Componente upstream |
| madebyollin/taehv | Autoencoder temporal | MIT | GitHub y este repo | Copia de pesos incluida |

## Limitaciones y advertencias

- No es un modelo de lenguajes: no ofrece generacion de texto, razonamiento, codigo ni capacidades de chat.
- Licencia mixta y no comercial: la inclusión de local-dream (CC BY-NC 4.0) impide el uso comercial del binario salvo autorizacion expresa; revisar el `NOTICE` de la aplicacion.
- El repositorio no contiene informacion sobre parametros, contexto, idiomas ni cuantizaciones; cualquier dato de ese tipo debe buscarse en los proyectos upstream.
- Riesgo operativo al ejecutar un binario nativo descargado: solo es seguro si el SHA-256 coincide con el publicado.
- Compatibilidad restringida a Android ABI 106 y telefonos Snapdragon; no se documenta soporte para otras plataformas.
- Los `pipeline` y metadatos de idioma no estan declarados en Hugging Face, por lo que las herramientas automaticas de la plataforma no pueden clasificarlo.
- La model card indica que la aplicacion descarga el artefacto por si misma: la descarga manual no esta recomendada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-dit-engine
- Aplicacion Nightmare (GitHub): https://github.com/AbrahamPaulJ/nightmare-mobile
- Release dit-engine-abi106-tilecut: https://github.com/AbrahamPaulJ/nightmare-mobile/releases/tag/dit-engine-abi106-tilecut
- local-dream: https://github.com/xororz/local-dream
- stable-diffusion.cpp: https://github.com/happyyzy/stable-diffusion.cpp
- madebyollin/taehv: https://github.com/madebyollin/taehv
