# laknoll/diathek-models

## Resumen

Diathek models es un repositorio de modelos de aprendizaje automatico convertidos a Core ML que utiliza Diathek, una aplicacion de macOS para restaurar diapositivas escaneadas. El repositorio lo mantiene el usuario laknoll e incluye dos redes independientes: Rio, para balance de blancos automatico, y Athens, para restauracion de rostros. No se trata de un modelo de lenguaje, sino de un paquete de modelos de vision orientados a la restauracion fotografica.

Rio deriva de la red AWB de Deep White-Balance Editing (Afifi y Brown, CVPR 2020) y opera sobre imagenes de 656 x 656 pixeles en sRGB. Athens deriva de CodeFormer (Zhou, Chan, Li y Loy, NeurIPS 2022) y restaura rostros alineados de 512 x 512 pixeles con un parametro de fidelidad. Ambos se distribuyen como paquetes Core ML comprimidos, con verificacion SHA-256 por commit, y cada modelo conserva la licencia de su trabajo original.

El repositorio ocupa aproximadamente 0,4 GB y su relevancia radica en ofrecer una via de despliegue local en macOS (Core ML) para dos tareas clasicas de restauracion de imagen, con scripts de conversion desde ONNX documentados en el repositorio de la aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision convertidas a Core ML (Rio: red AWB de Deep White-Balance Editing; Athens: CodeFormer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de imagen; Rio: entrada 1 x 3 x 656 x 656; Athens: entrada 1 x 3 x 512 x 512) |
| Tipos de cuantizacion | no disponible; pesos en Core ML a 16 bits (Rio) y 32 bits (Athens) |
| Idiomas soportados | no disponible (modelos de imagen, no de texto) |
| Licencia | per-model: Rio CC BY-NC-SA 4.0 (no comercial, share-alike); Athens S-Lab License 1.0 (no comercial) |
| Formato de pesos | Core ML (.mlpackage.zip); origen ONNX convertido con onnx2torch y coremltools |

## Arquitectura y entrenamiento

Rio es la red de balance de blancos automatico (AWB) de Deep White-Balance Editing, un trabajo de CVPR 2020 de Afifi y Brown. Recibe una imagen gamma-encoded sRGB de 1 x 3 x 656 x 656 en el rango 0 a 1, escalada para encajar y reflejada en el resto del cuadrado. Diathek ajusta un mapeo de color polinomico de 11 terminos desde la entrada a la salida y lo aplica a la imagen a tamano completo. La conversion se realizo desde ONNX con onnx2torch y coremltools, usando floats de 16 bits; el script de conversion y la comprobacion estan en `scripts/convert-rio` del repositorio de Diathek.

Athens es una conversion de CodeFormer (Zhou, Chan, Li y Loy, NeurIPS 2022), una red de restauracion de rostros basada en codebook. Recibe dos entradas: `input`, una imagen gamma-encoded sRGB de 1 x 3 x 512 x 512 en el rango -1 a 1 con el rostro alineado por ojos, punta de nariz y comisuras de la boca a la plantilla ArcFace; y `weight`, un valor escalar de fidelidad donde 0 restaura al maximo y 1 se mantiene lo mas cerca posible de la entrada. La salida `output` es el rostro restaurado con el mismo formato que la entrada. La conversion se hizo desde ONNX con onnx2torch y coremltools en floats de 32 bits, porque a 16 bits la red a veces elige otras entradas del codebook y cambia partes del rostro. El script y la comprobacion estan en `scripts/convert-athens` del repositorio de Diathek.

No se dispone de informacion sobre el numero de tokens, la composicion de los datasets de entrenamiento originales ni sobre el uso de RLHF o DPO, al tratarse de modelos de vision y no de lenguaje.

## Capacidades

- Balance de blancos automatico sobre imagenes en sRGB (Rio), con mapeo polinomico de 11 terminos aplicado a la imagen completa.
- Restauracion de rostros (Athens) con control de fidelidad mediante el parametro `weight` (0 restaura mas, 1 se mantiene mas fiel a la entrada).
- Deteccion y restauracion selectiva de rostros: Diathek restaura cada rostro que mira a la camara y es lo bastante nitido para distinguirse, y lo recompone sobre la imagen con un borde redondeado suave.
- Ejecucion local en macOS mediante Core ML.
- Verificacion de integridad: la aplicacion descarga los archivos por commit y comprueba su SHA-256.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Restauracion de diapositivas escaneadas en macOS: Diathek aplica Rio para corregir el balance de blancos y Athens para restaurar los rostros detectados, todo en local con Core ML.
- Digitalizacion de archivos fotograficos familiares: el pipeline de Rio (mapeo de color polinomico) corrige dominantes de color en escaneos de diapositivas antes de la restauracion de rostros.
- Correccion de color por lotes en flujos de trabajo de patrimonio: Rio permite estimar un mapeo de color a partir de una version reducida de 656 x 656 y aplicarlo a la imagen a tamano completo, lo que reduce el coste de computo por imagen.
- Restauracion de retratos con control de fidelidad: Athens permite ajustar `weight` entre 0 (maxima restauracion) y 1 (maxima fidelidad al original) segun el grado de deterioro del rostro.
- Integracion en aplicaciones nativas de macOS: los paquetes Core ML pueden cargarse directamente en apps Swift sin dependencias de Python en tiempo de ejecucion.
- Verificacion de integridad en despliegues: el uso de SHA-256 por archivo y descarga por commit permite auditar que version del modelo se ejecuta en produccion.
- Restauracion selectiva de grupos: Diathek restaura solo los rostros que miran a la camara y son suficientemente nitidos, evitando procesar caras de perfil o borrosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Rio ocupa 8.094.976 bytes (aproximadamente 8 MB) y Athens 349.209.679 bytes (aproximadamente 349 MB) en disco; el consumo en memoria durante la inferencia no se detalla.
- GPU recomendadas: no disponible. Al ser modelos Core ML, estan pensados para ejecutarse en hardware Apple (CPU, GPU o Neural Engine de Apple Silicon) en macOS.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual (NVIDIA/AMD); el despliegue previsto es en equipos Apple con soporte Core ML.
- Opciones de despliegue: Core ML en macOS (formato .mlpackage), a traves de la aplicacion Diathek; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a estos modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rio (Diathek) | Balance de blancos automatico | 1 x 3 x 656 x 656 sRGB (0 a 1) | CC BY-NC-SA 4.0 (no comercial) | Core ML en este repositorio; original Deep White-Balance Editing en GitHub |
| Athens (Diathek) | Restauracion de rostros | 1 x 3 x 512 x 512 sRGB (-1 a 1) + weight | S-Lab License 1.0 (no comercial) | Core ML en este repositorio; original CodeFormer en GitHub |
| Deep White-Balance Editing (original) | Balance de blancos automatico | no disponible | no disponible | Repositorio GitHub mahmoudnafifi/Deep_White_Balance |
| CodeFormer (original) | Restauracion de rostros | no disponible | S-Lab License 1.0 (no comercial) | Repositorio GitHub sczhou/CodeFormer |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencias no comerciales: Rio usa CC BY-NC-SA 4.0 (prohibido el uso comercial y obligacion de compartir igual) y Athens usa S-Lab License 1.0 (no comercial). Cualquier uso en producto o servicio comercial requiere revisar y obtener permisos de los titulares originales.
- Cada modelo conserva la licencia de su trabajo original; hay que consultar el `LICENSE.md` de cada carpeta.
- Rio aplica un mapeo de color polinomico de 11 terminos estimado sobre una version reducida (656 x 656) y lo extrapola a la imagen completa; no se documentan limites de precision en escenas con iluminacion mixta.
- Athens restaura solo rostros alineados a la plantilla ArcFace y que miran a la camara y son suficientemente nitidos; los rostros de perfil o borrosos no se procesan.
- La conversion de Athens a 16 bits provocaba cambios en partes del rostro por seleccion de otras entradas del codebook, por lo que se usa a 32 bits; esto aumenta el tamano del modelo (aproximadamente 349 MB).
- Riesgo de artefactos o alucinacion visual en la restauracion de rostros: CodeFormer puede generar detalles faciales no presentes en el original, especialmente con `weight` cercano a 0.
- No hay informacion sobre sesgos demograficos en la restauracion facial ni sobre el rendimiento con distintos tonos de piel.
- Dependencia de macOS y Core ML: no hay versiones para Linux, Windows ni formatos GGUF/ONNX listas para usar en este repositorio (aunque el origen sea ONNX).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas; no hay evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/laknoll/diathek-models
- Deep White-Balance Editing (original de Rio): https://github.com/mahmoudnafifi/Deep_White_Balance
- CodeFormer (original de Athens): https://github.com/sczhou/CodeFormer
- Scripts de conversion: `scripts/convert-rio` y `scripts/convert-athens` en el repositorio de Diathek (no se proporciona URL directa en la informacion disponible)
