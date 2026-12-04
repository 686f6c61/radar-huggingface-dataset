# AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int8-G128-P256-CTX2048

## Resumen

LightOnOCR-3-0.8B-AX650-GPTQ-Int8-G128-P256-CTX2048 es una distribucion cuantizada del modelo LightOnOCR-3, un modelo de 0,8 mil millones de parametros orientado a reconocimiento optico de caracteres (OCR) y comprension de documentos. La publica AXERA-TECH (Axera Semiconductor), fabricante de SoC de inferencia de IA, y esta empaquetada especificamente para su despliegue en el acelerador AX650 mediante cuantizacion GPTQ de 8 bits con grupos de 128, tamano de parche 256 y una ventana de contexto de 2048 tokens, segun indican las siglas del identificador.

El interes de esta ficha reside en que no es un modelo base, sino un artefacto de despliegue: una version comprimida y adaptada al hardware AX650 que permite ejecutar tareas de OCR y extraccion de texto sobre un SoC de bajo consumo en lugar de una GPU. Esto la hace relevante para escenarios de borde (edge), procesamiento documental en dispositivo y sistemas empotrados donde no se dispone de aceleradores de datacenter.

La informacion publica disponible es muy limitada: la model card solo declara la licencia Apache 2.0, sin detallar arquitectura, datos de entrenamiento ni evaluaciones. Por tanto, buena parte de las especificaciones se marcan como no disponibles, y las cifras que aparecen derivan directamente del nombre del repositorio y de la naturaleza conocida del hardware AX650.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LightOnOCR-3; la variante es una exportacion cuantizada para AX650) |
| Parametros totales | 0,8 mil millones (segun el identificador del repositorio) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (segun el sufijo CTX2048) |
| Tipos de cuantizacion | GPTQ Int8, grupos de 128 (G128), tamano de parche 256 (P256) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (presumiblemente formato propietario o intermedio para el SDK de AX650) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LightOnOCR-3. Por el nombre y el tamano (0,8B) se trata de un modelo compacto, presumiblemente un transformer orientado a tareas de vision-lenguaje aplicadas a OCR, pero la model card no confirma capa, atencion, tokenizador ni estrategia de entrenamiento.

Respecto al proceso de cuantizacion, el identificador describe una conversion GPTQ a 8 bits con agrupacion de 128 pesos por grupo y un tamano de parche de 256, ademas de una ventana de contexto fijada en 2048 tokens. Esta configuracion esta pensada para el compilador y el runtime de AX650, que ejecuta la inferencia en la NPU del SoC. No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, segun el proposito declarado por el nombre del modelo.
- Extraccion de texto estructurado a partir de documentos escaneados o fotografias.
- Procesamiento en dispositivo sobre el SoC AX650, sin necesidad de GPU dedicada.
- Ventana de contexto de 2048 tokens, adecuada para documentos de extension moderada.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes en dispositivos de borde: el modelo, ejecutado sobre AX650, puede extraer texto de documentos capturados por camara en terminales de punto de venta o escaneres de oficina sin enviar imagenes a la nube, lo que reduce latencia y cumple requisitos de privacidad.
- Lectura de matriculas y documentacion en sistemas de control de acceso: con 0,8B parametros y contexto de 2048 tokens, encaja en un SoC de bajo consumo para procesar imagenes de forma local en barreras y tornos.
- Procesamiento de formularios en impresoras y multifuncion: integrado en el firmware del dispositivo, permite extraer campos de documentos escaneados antes de enviarlos a un servidor.
- Kioscos de autoservicio con identificacion documental: el modelo puede leer DNI, pasaportes o tarjetas y devolver texto estructurado en el propio terminal, evitando el coste de una GPU.
- Digitalizacion en entornos industriales aislados: en plantas o almacenes sin conectividad, la inferencia local sobre AX650 permite procesar etiquetas y hojas de ruta.
- Archivado documental en sistemas empotrados de bajo coste: al ser una cuantizacion Int8 de 0,8B, el modelo se ajusta a memorias reducidas y permite desplegar OCR en flotas de dispositivos economicos.
- Preprocesado en pipelines de captura masiva: como paso previo a un modelo mayor en servidor, el modelo local filtra y transcribe documentos, reduciendo el ancho de banda necesario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC AX650 de Axera, con NPU dedicada; la cuantizacion Int8 y el formato del repositorio estan adaptados a este acelerador.
- VRAM estimada: no aplica en el sentido de GPU; el modelo se ejecuta en la memoria del SoC. Para una estimacion orientativa, 0,8B parametros en Int8 ocupan aproximadamente 0,8 GB de pesos, mas overhead de activaciones y runtime.
- GPU recomendadas: no disponibles; el artefacto esta pensado para AX650, no para GPU de escritorio o datacenter.
- Compatibilidad con GPU de consumo: no confirmada; al estar empaquetado para el SDK de Axera, no se garantiza su carga en llama.cpp, vLLM u Ollama.
- Opciones de despliegue: runtime y herramientas de Axera para AX650; no se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightOnOCR-3-0.8B-AX650 (esta ficha) | 0,8B | 2048 | Apache 2.0 | Hugging Face, orientado a AX650 |
| LightOnOCR-3 base | no disponible | no disponible | no disponible | no confirmado en la informacion |
| Otros modelos OCR compactos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, por lo que se desconoce su comportamiento en dominios o idiomas concretos.
- Riesgo de alucinacion en la transcripcion de documentos con baja calidad de imagen, tipografias poco comunes o tablas complejas; no hay evaluaciones publicadas que lo cuantifiquen.
- Ventana de contexto limitada a 2048 tokens, lo que restringe documentos largos o paginas densas.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto esta atado al hardware AX650; su utilidad fuera de esa plataforma no esta garantizada.
- Al ser una cuantizacion Int8, puede haber perdida de precision frente al modelo base, no documentada.
- El repositorio registra cero descargas y cero likes, y no incluye pipeline declarado; conviene validar el artefacto antes de usarlo en produccion.
- No se ofrecen garantias de mantenimiento, versionado ni soporte por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int8-G128-P256-CTX2048
- Sitio corporativo de Axera Semiconductor: https://axera-tech.com/en
- Producto AX650 (familia M57): https://www.axera-tech.com/en/product/2826.html
