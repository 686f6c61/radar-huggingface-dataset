# lakshitagg/embeddinggemma-2-270m-sm8750

## Resumen
`lakshitagg/embeddinggemma-2-270m-sm8750` es una compilacion no oficial del codificador de texto EmbeddingGemma 2 de Google, recompilado especificamente para la NPU Hexagon V79 del SoC Qualcomm Snapdragon 8 Elite (SM8750). El autor, `lakshitagg`, parte del archivo base `litert-community/embeddinggemma-2-740m-litert-lm` y recompila unicamente el encoder de texto, manteniendo sin cambios el tokenizador, el embedder y los metadatos originales.

El artefacto se empaqueta con `litert-lm-builder` y se distribuye en formato LiteRT-LM, con un tamano de fichero de 185.499.648 bytes (unos 176,9 MiB) y longitudes de entrada soportadas de 128, 256, 512 y 1024 tokens. La motivacion del autor es corregir una discrepancia numerica observada en el build oficial para SM8750 de `litert-community/embeddinggemma-2-text-270m-litert-lm` (revision 9be6e8b), cuyos vectores difieren notablemente de los del fichero de CPU.

Es relevante para desarrolladores que despliegan busqueda semantica y recuperacion en dispositivos moviles con Snapdragon 8 Elite, porque ofrece una ejecucion en NPU con latencias muy bajas (5,9 ms por nota medida) y vectores praticamente equivalentes a los de CPU (coseno medio de 0,997). Su licencia es Apache 2.0 y el pipeline declarado es `feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto EmbeddingGemma 2 compilado a LiteRT-LM para NPU Hexagon V79 (SM8750) |
| Parametros totales | No disponible (el identificador del artefacto indica 270M; el modelo base declara 740M en el repo de origen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1024 tokens (longitudes de entrada compiladas: 128, 256, 512, 1024) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (unico fichero de 185.499.648 bytes, SHA-256 `7e680ac3ef33bdafa804c5a2c15c96eb7f9d353a249ec0486f157bcadb6fe1ca`) |

## Arquitectura y entrenamiento
El artefacto no es un entrenamiento nuevo, sino una recompilacion del encoder de texto de EmbeddingGemma 2. La fuente usada es `embeddinggemma-2-740m_NPU_Uncompiled.litertlm`, procedente de `litert-community/embeddinggemma-2-740m-litert-lm`. La compilacion se realizo con `apply_plugin_main` de ai-edge-litert 2.4.1 junto con Qualcomm QAIRT 2.52.0.261104, empleando los flags `--soc_model SM8750 --qualcomm_enable_weight_sharing=true`. El empaquetado final se hizo con `litert-lm-builder` 0.21.0.

El tokenizador, el embedder y los metadatos se copian sin modificar del fichero de Google. El resultado se ejecuta exclusivamente en la NPU del SM8750. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, composicion del corpus ni si hubo etapas de RLHF/DPO, ya que la model card del artefacto no lo documenta.

## Capacidades
- Extraccion de caracteristicas y generacion de embeddings de texto (pipeline `feature-extraction`).
- Busqueda semantica y recuperacion sobre conjuntos de notas o documentos cortos en dispositivo.
- Ejecucion en NPU Hexagon V79 del Snapdragon 8 Elite (SM8750), sin uso de CPU.
- Compatibilidad con LiteRT-LM 0.21.0 y QNN 2.53.0 para el despliegue en dispositivo.
- Soporte de longitudes de entrada de 128, 256, 512 y 1024 tokens.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Busqueda semantica en notas personales en movil: el modelo indexa notas cortas y recupera la nota relevante ante una pregunta, con 5,9 ms por nota en NPU y una tasa de acierto de 7 de 8 preguntas en las pruebas del autor.
- Recuperacion aumentada en aplicaciones on-device: embeddings de fragmentos de hasta 1024 tokens para alimentar un RAG local sin salida a servidor, aprovechando la ultima coincidencia coseno de 0,996 con los vectores de CPU.
- Clasificacion y deduplicacion de texto en dispositivo: agrupar mensajes o titulos por similitud coseno en aplicaciones de mensajeria o notas, con latencia de milisegundos.
- Filtrado previo a modelos generativos: usar el encoder como primera etapa de recuperacion para seleccionar contexto antes de invocar un LLM en el mismo SoC, ahorrando invocaciones costosas.
- Recomendacion de contenido local: generar embeddings de catalogo y preferencias para ranked lists en apps sin conexion.
- Migracion de un pipeline existente de CPU a NPU: sustituir el fichero oficial de SM8750 (coseno medio 0,802 frente a CPU) por este build (0,997) sin cambiar el codigo de aplicacion.
- Validacion en simulador de Qualcomm: reproducir los resultados del autor (40 notas, 50 preguntas, 47 aciertos y los mismos 3 fallos que CPU) antes de desplegar en hardware.

## Benchmarks y rendimiento

Mediciones del autor en un Galaxy S25 Ultra con LiteRT-LM 0.21.0 y QNN 2.53.0, sobre 12 notas cortas y 8 preguntas:

| Variante | Coseno medio vs. CPU | Peor coseno vs. CPU | Nota correcta encontrada | Tiempo por nota |
|---|---|---|---|---|
| Este fichero (NPU) | 0,997 | 0,996 | 7 de 8 | 5,9 ms |
| Fichero oficial SM8750 (NPU) | 0,802 | 0,732 | 6 de 8 | 5,9 ms |
| Fichero de CPU | 1 (referencia) | 1 (referencia) | 8 de 8 | 43-53 ms |

En el simulador de Qualcomm, con 40 notas y 50 preguntas, este fichero y el modelo de CPU obtuvieron 47 aciertos cada uno, con los mismos tres fallos.

## Requisitos de hardware
- Ejecucion exclusiva en NPU Hexagon V79 del Snapdragon 8 Elite (SM8750); no esta pensado para GPU ni CPU.
- Tamano en disco: 185.499.648 bytes (unos 176,9 MiB); el repo ocupa 0,2 GB.
- No cabe ni esta soportado en GPUs de consumo (RTX, A100, H100) ni en telefonos con otro SoC.
- Despliegue mediante LiteRT-LM 0.21.0 con QNN 2.53.0.
- Latencia medida: 5,9 ms por nota en NPU frente a 43-53 ms en CPU en las pruebas del autor.
- No disponible: VRAM estimada, throughput sostenido y consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| `lakshitagg/embeddinggemma-2-270m-sm8750` (este) | 270M (segun nombre); 740M en base | 1024 tokens (compilado) | NPU SM8750 (Hexagon V79) | Apache 2.0 | Build no oficial |
| `litert-community/embeddinggemma-2-text-270m-litert-lm` | 270M | no disponible | LiteRT-LM (CPU/NPU) | Apache 2.0 | Oficial; build SM8750 con coseno 0,802 vs CPU |
| `litert-community/embeddinggemma-2-740m-litert-lm` | 740M | no disponible | LiteRT-LM | Apache 2.0 | Oficial; base usada por este build |

No se dispone de datos publicados de otros encoders de texto comparables en NPU SM8750 en la informacion proporcionada.

## Limitaciones y advertencias
- Build no oficial: el propio autor lo declara, por lo que no hay garantias de mantenimiento ni de equivalencia funcional con futuros builds de Google.
- Solo funciona en la NPU del Snapdragon 8 Elite (SM8750); en cualquier otro hardware no es utilizable.
- No es un modelo generativo: no produce texto, solo embeddings.
- El artefacto no documenta los idiomas soportados ni los sesgos del modelo original.
- En la prueba principal, este build no alcanzo el 8 de 8 de CPU (7 de 8); el simulador indica el mismo patron de fallos.
- El repo tiene 0 descargas y 0 likes: no existe validacion por parte de la comunidad.
- El nombre del repo (270m) difiere del repositorio base citado (740m); no se aclara la discrepancia.
- Licencia Apache 2.0 en el artefacto, aunque debe verificarse la licencia del modelo base y del modelo original de Google antes de uso comercial en produccion.
- No se documentan restricciones de contexto mas alla de 1024 tokens compilados.

## Enlaces
- Hugging Face: https://huggingface.co/lakshitagg/embeddinggemma-2-270m-sm8750
- Modelo base: https://huggingface.co/litert-community/embeddinggemma-2-740m-litert-lm
- Repo oficial de referencia para SM8750: `litert-community/embeddinggemma-2-text-270m-litert-lm` (revision 9be6e8b)
- LiteRT: https://github.com/google-ai-edge/LiteRT
- No se han encontrado papers ni blogs adicionales en la informacion disponible.
