# AbrahamPJ/nightmare-dit-engine

## Resumen

Nightmare DiT engine no es un modelo de lenguaje en el sentido habitual, sino un artefacto binario de inferencia: una biblioteca compartida `libdit_engine.so` empaquetada en el zip `dit-engine-abi106-tilecut.zip` (1,1 GB de repositorio). Lo publica el desarrollador AbrahamPJ como segundo host del zip que ya distribuye en las releases de GitHub de su aplicación Nightmare, una app móvil de imagen y vídeo que ejecuta modelos de difusión (DiT) de forma local en teléfonos con SoC Snapdragon. El propósito declarado es servir de espejo para redes donde `github.com` no es accesible; la propia app descarga el artefacto automáticamente.

El componente se compila en integración continua a partir de tres proyectos de código abierto: `xororz/local-dream` (licencia CC BY-NC 4.0), `stable-diffusion.cpp` (fork de happyyzy) y `ggml` (MIT), aplicando los parches incluidos en `backend-patches/dit/` de la aplicación. Por tanto, el motor hereda las restricciones de la licencia CC BY-NC 4.0 de local-dream: uso exclusivamente no comercial.

Es relevante para desarrolladores que trabajen en inferencia de difusión en dispositivos Android con aceleración Qualcomm, porque documenta un pipeline reproducible de compilación (ABI 106, empaquetado "tilecut") y ofrece un binario verificable mediante hash SHA-256. No debe confundirse con un checkpoint de pesos: el repositorio no contiene safetensors ni GGUF, sino código nativo compilado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia nativo para modelos de difusión (DiT) basado en stable-diffusion.cpp y ggml; no es un modelo de pesos |
| Parámetros totales | no disponible (no aplica: artefacto binario) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible en la información proporcionada; el motor usa ggml, que habitualmente soporta cuantizaciones de ese ecosistema, pero no se confirma en la model card |
| Idiomas soportados | no disponible |
| Licencia | mixta (`license: other`, `license_name: mixed`): componentes CC BY-NC 4.0 (local-dream), MIT (ggml) y los términos de stable-diffusion.cpp; uso no comercial |
| Formato de pesos | no aplica; el artefacto es `libdit_engine.so` dentro de `dit-engine-abi106-tilecut.zip` (SHA-256 `43d6c7c91ab28ff222e6ecb1eba8bbebc57e0bf5ce88de3f5943ffa8a7177a02`) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un motor de ejecución. La arquitectura subyacente corresponde a la pila de `stable-diffusion.cpp` sobre `ggml`, que implementa la inferencia de modelos de difusión (incluidos transformers de difusión, DiT) en C/C++ con backend CPU y, presumiblemente, aceleración por GPU móvil Qualcomm dado el enfoque de la app en Snapdragon. El fork concreto es `happyyzy/stable-diffusion.cpp`, y sobre él se aplican los parches del directorio `backend-patches/dit/` del repositorio de la aplicación.

El artefacto se compila en CI y se etiqueta como `abi106-tilecut`, lo que sugiere una compilación dirigida a una ABI concreta de Android (nivel de API 106 en la nomenclatura del proyecto) y una estrategia de "tilecut" para el procesado por teselas, habitual en difusión de alta resolución en memoria limitada. No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones algorítmicas propias, porque el repositorio no entrena ningún modelo. La verificación de integridad se realiza por hash SHA-256 contra la release de GitHub correspondiente.

## Capacidades

- Ejecución local de modelos de difusión para generación de imagen y vídeo en dispositivos Snapdragon, según la descripción de la app Nightmare.
- Empaquetado como biblioteca nativa Android (`.so`) cargable por la aplicación anfitriona.
- Distribución espejo con verificación criptográfica (SHA-256) del binario frente a la release oficial de GitHub.
- Procesado por teselas ("tilecut") para gestionar memoria en inferencia de difusión de alta resolución.
- No incluye capacidades de lenguaje, razonamiento, código, tool calling, agentes ni multilingüismo: no es un modelo generativo de texto.
- No se documentan modos especiales (thinking, visión, audio) más allá de la generación de imagen y vídeo que habilita la app.

## Casos de uso

- Distribución en redes restringidas: servir el zip del motor desde Hugging Face cuando `github.com` no es accesible, manteniendo la misma suma SHA-256 para que la app valide la integridad antes de cargar la biblioteca.
- Desarrollo de apps Android de generación de imagen: integrar `libdit_engine.so` como backend nativo en una aplicación que ejecute modelos de difusión en el dispositivo sin depender de servicios en la nube.
- Inferencia de difusión en móvil con Snapdragon: aprovechar el binario compilado para ABI 106 y el empaquetado tilecut en teléfonos con memoria limitada, evitando recompilar la pila C/C++ desde cero.
- Reproducción de builds: usar los parches de `backend-patches/dit/` y las fuentes (local-dream, stable-diffusion.cpp, ggml) para reconstruir el binario y auditar su procedencia en un entorno de CI propio.
- Investigación en eficiencia de difusión: comparar el rendimiento del motor en distintos SoC Snapdragon con el mismo artefacto y las mismas condiciones de teselado.
- Prototipado de apps de vídeo generativo local: emplear el motor como capa de ejecución para pipelines de vídeo corto en el dispositivo, sujeto a la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible; al ser inferencia en dispositivo, depende del modelo de difusión cargado y del teselado, no del binario en sí.
- GPU recomendadas: no disponibles; el proyecto está orientado a SoC Snapdragon de Qualcomm según la model card, sin lista de modelos concretos.
- Compatibilidad con GPU de consumo (NVIDIA/AMD): no documentada; el artefacto es una biblioteca Android (`.so`), no un binario de escritorio.
- Opciones de despliegue: carga dentro de la app Nightmare; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.
- Almacenamiento: el zip ocupa aproximadamente 1,1 GB según el tamaño del repositorio.

## Comparativa con modelos similares

| Artefacto | Tipo | Plataforma | Licencia | Distribución |
|---|---|---|---|---|
| Nightmare DiT engine (este repo) | Motor de inferencia de difusión compilado | Android / Snapdragon | Mixta, no comercial (CC BY-NC 4.0 + MIT) | Hugging Face + GitHub releases |
| xororz/local-dream | Proyecto de inferencia de difusión local (fuente) | Móvil | CC BY-NC 4.0 | GitHub |
| happyyzy/stable-diffusion.cpp | Implementación de difusión en C/C++ sobre ggml (fuente) | Multiplataforma | Según el proyecto original | GitHub |
| ggml | Biblioteca de tensores en C | Multiplataforma | MIT | GitHub |

No se dispone de comparativas de rendimiento con otros motores de difusión móvil en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de pesos: no puede cargarse con transformers, vLLM ni llama.cpp, y no genera texto.
- Licencia no comercial: al derivar de local-dream (CC BY-NC 4.0), el uso comercial del binario requiere revisar los términos y el `NOTICE` de la aplicación; la licencia declarada es "mixed" y conviene auditar cada componente.
- El repositorio es un espejo de una release de GitHub; si el binario y el hash no coinciden, la app podría rechazar la carga o ejecutar código no verificado.
- Dependencia de la app anfitriona: el motor no es autónomo y su interfaz está ligada a la ABI y a los parches de Nightmare.
- Sin documentación de sesgos, alucinación o limitaciones idiomáticas porque no es un modelo generativo de lenguaje; los riesgos éticos recaen en los modelos de difusión que ejecute.
- Sin datos públicos de rendimiento, estabilidad ni compatibilidad con modelos concretos de difusión; la validación en producción corre a cargo del integrador.
- Fecha de creación y actualización del repositorio (2026) y ausencia de descargas y documentación adicional limitan la confianza para uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-dit-engine
- Release del binario en GitHub: https://github.com/AbrahamPaulJ/nightmare-mobile/releases/tag/dit-engine-abi106-tilecut
- Aplicación Nightmare: https://github.com/AbrahamPaulJ/nightmare-mobile
- Proyecto local-dream: https://github.com/xororz/local-dream
- Fork de stable-diffusion.cpp: https://github.com/happyyzy/stable-diffusion.cpp
- ggml: https://github.com/ggerganov/ggml
