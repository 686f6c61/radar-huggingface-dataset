# BOAR-App/boar-offline

## Resumen

BOAR-App/boar-offline no es un modelo de lenguaje en sentido estricto, sino un repositorio de distribucion que aloja los APKs offline de BOAR, un asistente de investigacion open source para Android que responde en el propio telefono y cita fuentes. Cada APK empaqueta los pesos cuantizados del modelo, el indice de busqueda y una biblioteca de referencia, de modo que la aplicacion funciona sin red, ni siquiera en el primer arranque.

El modelo generador subyacente es Qwen3-4B-Instruct-2507 en cuantizacion Q4_K_M (o, en la variante ligera, Qwen3-1.7B Q4_K_M procedente del repositorio de unsloth), ejecutado con llama.cpp dentro de un pipeline de RAG local sobre unos 50.000 articulos de Wikipedia Vital Articles. El repositorio existe porque los APKs superan el limite de 2 GiB por fichero de las releases de GitHub.

Su relevancia actual es practica: demuestra un patron de despliegue de LLM completamente local en movil, con verificacion criptografica de cada fichero (SHA-256) y empaquetado reproducible mediante un script de build. El tamano total del repositorio es de 11,0 GB y la licencia es mixta ("other"/"mixed"), con un NOTICE que detalla las condiciones por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), inferencia via llama.cpp |
| Parametros totales | 4B (variante principal Qwen3-4B-Instruct-2507); 1,7B en la variante ligera |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo generador), Q8 (bge-small-en-v1.5 y SDXS-512) |
| Idiomas soportados | no disponible |
| Licencia | Mixta ("other"/"mixed"); Qwen3 Apache 2.0, bge-small MIT, Wikipedia CC BY-SA 4.0, SDXS Open RAIL++-M, app MIT |
| Formato de pesos | GGUF (empaquetado dentro de APK Android arm64) |

## Arquitectura y entrenamiento

El componente generador es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros afinado para instrucciones, del que este repositorio solo redistribuye los pesos en GGUF Q4_K_M. No hay entrenamiento propio ni fine-tuning por parte de BOAR-App: la model card no documenta datos de entrenamiento, tokens vistos ni procesos de RLHF o DPO, y todo ello debe consultarse en la ficha del modelo base.

La innovacion tecnica del paquete no esta en el modelo sino en el sistema: un pipeline RAG embebido que combina el generador con el encoder bge-small-en-v1.5 (Q8) sobre una biblioteca de aproximadamente 50.000 articulos de Wikipedia Vital Articles, mas un modulo de dibujo basado en SDXS-512 Q8. Los APKs se construyen con el script `scripts/build-offline-apk.sh` de la rama `feat/offline-bundle`, que valida cada fichero contra el catalogo de la app antes de empaquetarlo; en el primer arranque la aplicacion extrae los pesos, une las piezas (cada una por debajo de 1 GiB) y verifica su SHA-256.

## Capacidades

- Generacion de texto y respuesta a preguntas con citas de fuentes (RAG local sobre Wikipedia Vital Articles).
- Funcionamiento 100 % offline en Android arm64, incluido el primer arranque, en modo avion.
- Recuperacion semantica local mediante bge-small-en-v1.5 Q8.
- Generacion de imagenes o bocetos en el "designer lab" con SDXS-512 Q8.
- Verificacion de integridad de los ficheros empaquetados mediante SHA-256.
- Posibilidad de anadir otros modelos y paquetes desde la app (requiere conexion).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente de investigacion sin conexion en movil: el usuario consulta temas y recibe respuestas con fuentes citadas, gracias al pipeline RAG sobre 50.000 articulos empaquetado en el APK; adecuado en entornos sin cobertura o con requisitos de privacidad.
- Uso en campo o zonas sin red: investigadores, estudiantes o personal de campo que necesitan consultar conocimiento enciclopedico en un telefono sin SIM ni wifi, con la garantia de que no se envia trafico a ningun servidor.
- Escenarios de privacidad estricta: al no requerir red ni en el primer arranque, el dispositivo no filtra consultas; util para entornos con politicas de confidencialidad.
- Despliegue en dispositivos gestionados: administradores que instalan el APK firmado (certificado `7cf514f9…`, CN=BOAR) en flotas de telefonos de 8 o 12 GB y verifican la integridad con `apksigner` y `sha256sum`.
- Creacion de bocetos o ilustraciones locales: el modulo designer lab con SDXS-512 permite generar imagenes sin conexion, por ejemplo para notas o material didactico.
- Base para desarrolladores que quieran replicar el patron: la rama `feat/offline-bundle` y el script de build permiten empaquetar otros modelos GGUF con el mismo mecanismo de verificacion y firma.
- Evaluacion de LLM en dispositivo: el paquete sirve como banco de pruebas realista de latencia y consumo en telefonos de gama media (en un telefono de 8 GB con el 4B se observaron unos 30 s hasta la primera palabra).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el APK con Qwen3-4B Q4_K_M ocupa 3,45 GB y el de Qwen3-1.7B Q4_K_M ocupa 2,06 GB; el primer arranque necesita varios GB libres para extraer y unir los ficheros.
- Dispositivos recomendados: telefonos Android arm64 de 12 GB para la variante 4B ("mejores respuestas, mas lento") y de 8 GB para la variante 1,7B.
- Rendimiento observado: en un telefono de 8 GB con el modelo 4B, aproximadamente 30 s hasta la primera palabra (prueba de rc1 en modo avion, octubre de 2026).
- No aplica a GPU de escritorio: el despliegue es exclusivamente Android arm64 mediante llama.cpp; no se documentan opciones vLLM, TGI, Ollama ni llama.cpp en servidor.
- Latencia y throughput: no disponibles salvo el dato de tiempo hasta el primer token citado.

## Comparativa con modelos similares

| Aspecto | BOAR offline (Qwen3-4B Q4_K_M) | BOAR offline (Qwen3-1.7B Q4_K_M) | Qwen3-4B-Instruct-2507 (original) |
|---|---|---|---|
| Parametros | 4B | 1,7B | 4B |
| Contexto | no disponible | no disponible | no disponible |
| Cuantizacion | Q4_K_M | Q4_K_M | pesos originales |
| Licencia | Mixta (componente Qwen Apache 2.0) | Mixta (componente Qwen Apache 2.0) | Apache 2.0 |
| Disponibilidad | APK Android arm64 offline | APK Android arm64 offline | Hugging Face |
| Uso previsto | RAG local en movil | RAG local en movil de 8 GB | Inferencia general |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia mixta: cada componente tiene su propia licencia (Apache 2.0, MIT, CC BY-SA 4.0 y CreativeML Open RAIL++-M con restricciones de uso); es obligatorio revisar el NOTICE antes de cualquier uso comercial o redistribucion.
- La variante 4B es lenta en telefonos de 8 GB (unos 30 s hasta la primera palabra); para esos dispositivos se recomienda la de 1,7B.
- Los APKs offline de rc2 aun no han completado la prueba en modo avion en telefono; solo rc1 la supero.
- El primer arranque requiere varios GB de espacio libre y un proceso de extraccion y union de piezas.
- Un APK compilado por el usuario se firma con su propia clave y no puede instalarse sobre una version oficial de BOAR.
- El conocimiento del asistente esta acotado a la biblioteca empaquetada (Wikipedia Vital Articles); fuera de ella el riesgo de alucinacion recae en el modelo generador.
- No se documentan idiomas soportados ni longitud de contexto; deben consultarse en la ficha de Qwen3-4B-Instruct-2507.
- Los resultados de busqueda web obtenidos no son relevantes (se refieren al animal jabali, no al proyecto BOAR).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BOAR-App/boar-offline
- Repositorio de la aplicacion: https://github.com/rferrari/boar-app
- Release v2.0.0-rc2: https://github.com/rferrari/boar-app/releases/tag/v2.0.0-rc2
- Release v2.0.0-rc1: https://github.com/rferrari/boar-app/releases/tag/v2.0.0-rc1
- Rama de empaquetado offline: https://github.com/rferrari/boar-app/tree/feat/offline-bundle
- Aviso de licencias: https://github.com/rferrari/boar-app/blob/main/android-native/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Pesos cuantizados de referencia: https://huggingface.co/unsloth
- Modelo de embeddings: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo de dibujo: https://huggingface.co/concedo/sdxs-512-tinySDdistilled-GGUF
