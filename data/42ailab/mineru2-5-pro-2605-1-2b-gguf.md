# 42ailab/MinerU2.5-Pro-2605-1.2B-GGUF

## Resumen

MinerU2.5-Pro-2605-1.2B-GGUF es una conversión cuantizada del modelo multimodal de parsing de documentos MinerU2.5-Pro desarrollado por OpenDataLab. El modelo original es un transformer multimodal de aproximadamente 1.200 millones de parámetros (494 millones en los pesos safetensors del repositorio base) especializado en reconocimiento óptico de caracteres (OCR) y reconstrucción estructurada de documentos: extrae texto, tablas, fórmulas matemáticas y orden de lectura de imágenes, escaneos y capturas de PDF, devolviendo contenido editable y copiable.

La aportación de 42ailab en este repositorio no es un modelo nuevo, sino la conversión de los pesos abiertos a formato GGUF con dos artefactos: un decodificador de texto de unos 0,38 GB en cuantización Q4_K_M y un codificador visual de unos 1,27 GB. El resultado es un paquete que se ejecuta de forma totalmente local y offline en macOS, Windows y Linux mediante llama.cpp, sin necesidad de enviar documentos a la nube.

El modelo es relevante porque demuestra que un modelo de 1,2B parámetros puede alcanzar una puntuación global de 95,72 en OmniDocBench v1.6 (según el informe oficial de OpenDataLab), compitiendo con sistemas mucho mayores gracias a ingeniería de datos más que a escala de parámetros. La licencia Apache-2.0 y la posibilidad de ejecución en hardware de consumo lo hacen atractivo para flujos documentales con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + decodificador de texto) para parsing de documentos |
| Parametros totales | 494.032.768 (pesos safetensors del modelo base); nomenclatura comercial 1.2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ~8192 tokens por llamada (una página o imagen) |
| Tipos de cuantizacion | Q4_K_M (decodificador de texto, ~0,38 GB); codificador visual ~1,27 GB |
| Idiomas soportados | zh, en (chino e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de dos componentes: un codificador visual que procesa la imagen de la página y un decodificador de texto que genera la representación estructurada del contenido. El enfoque declarado por OpenDataLab es "entender primero el layout completo de la página y después leer cada bloque en detalle", lo que permite segmentar el documento en cuerpo de texto, tablas, fórmulas y orden de lectura correcto, incluyendo documentos multicolumna y con mezcla de texto e imágenes.

La innovación principal del modelo original no reside en la escala sino en la ingeniería de datos: con solo 1,2B parámetros alcanza resultados de referencia en OmniDocBench v1.6. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La conversión a GGUF realizada por 42ailab mantiene la licencia Apache-2.0 del modelo original y fue verificada comparando la salida cuantizada contra la versión de precisión completa sobre 100 imágenes aleatorias de OmniDocBench v1.6, con un 64% de salidas idénticas carácter a carácter y un 90% con diferencias de longitud inferiores al 10%.

## Capacidades

- Reconocimiento de texto (OCR) sobre imágenes, escaneos y capturas de PDF.
- Reconstrucción de tablas en formato estructurado (métrica TEDS de 93,62 en OmniDocBench v1.6).
- Reconocimiento y transcripción de fórmulas matemáticas (métrica CDM de 97,15).
- Detección de layout y restauración del orden de lectura en documentos multicolumna y con mezcla de texto e imagen.
- Salida de contenido estructurado y editable (cuerpo de texto, tablas, fórmulas).
- Procesamiento de una página o imagen por llamada, con contexto de ~8192 tokens.
- Ejecución 100% local y offline mediante llama.cpp, sin dependencia de servicios en la nube.
- Soporte de los idiomas chino e inglés.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Digitalización de contratos con requisitos de privacidad: el modelo procesa cada página localmente, sin que el documento salga del dispositivo, lo que encaja con material legal o confidencial que no puede subirse a servicios en la nube.
- Extracción de tablas de informes financieros: la reconstrucción estructurada de tablas (TEDS 93,62) permite convertir tablas de balances y estados de resultados en datos editables para su posterior carga en hojas de cálculo o bases de datos.
- Conversión de artículos científicos a texto editable: el reconocimiento de fórmulas (CDM 97,15) y el respeto del orden de lectura en documentos multicolumna facilitan la migración de papers a formatos como Markdown o LaTeX.
- Procesamiento de historiales médicos escaneados: al ejecutarse offline en hardware de consumo, permite digitalizar registros clínicos en entornos donde el cumplimiento normativo impide el envío de datos a terceros.
- Automatización de pipelines de ingesta documental: integrado en el motor 42model, que alimenta las páginas de un PDF una a una, sirve para digitalizar lotes de documentos en estaciones de trabajo con macOS, Windows o Linux.
- Archivado y búsqueda de documentación interna: la extracción de texto estructurado de manuales y expedientes permite indexar el contenido para sistemas de búsqueda corporativos sin exponer los originales.
- Digitalización de material académico y administrativo en chino e inglés: el soporte nativo de ambos idiomas cubre la conversión de expedientes y publicaciones bilingües.

## Benchmarks y rendimiento

Resultados citados del informe oficial de OpenDataLab para la versión 2605 sobre OmniDocBench v1.6 (no medidos por 42ailab):

| Benchmark | Resultado |
|---|---|
| OmniDocBench v1.6 puntuación global | 95,72 |
| Restauración de tablas (TEDS) | 93,62 |
| Reconocimiento de fórmulas (CDM) | 97,15 |

Verificación de fidelidad de la cuantización realizada por 42ailab sobre 100 imágenes aleatorias de OmniDocBench v1.6:

| Criterio | Resultado |
|---|---|
| Salida idéntica carácter a carácter frente a precisión completa | 64 / 100 |
| Diferencia de longitud de salida inferior al 10% | 90 / 100 |
| Degradación sistemática de calidad | Ninguna |

## Requisitos de hardware

- VRAM estimada: el paquete GGUF ocupa aproximadamente 1,65 GB (0,38 GB del decodificador Q4_K_M más 1,27 GB del codificador visual), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; también puede ejecutarse en CPU. No se especifican modelos concretos (RTX 4090, A100, H100) en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del paquete cuantizado.
- Opciones de despliegue: llama.cpp y la aplicación de escritorio 42model (Model Library → OCR → More models → MinerU2.5-Pro). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.
- Requisito importante: el codificador visual es obligatorio junto con el decodificador de texto; ambos se descargan conjuntamente.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos alternativos comparables (parámetros, contexto, rendimiento o licencia). No disponible.

## Limitaciones y advertencias

- Procesa una sola página o imagen por llamada: el contexto de ~8192 tokens no cubre documentos multipágina, que deben alimentarse página a página.
- Está diseñado para parsing de documentos, no para captura de texto genérica; su ventaja se concentra en tablas, fórmulas y layouts complejos.
- El codificador visual es imprescindible: no puede usarse el decodificador de texto de forma aislada.
- Idiomas limitados a chino e inglés; no se garantiza calidad en otros idiomas.
- La cuantización Q4_K_M introduce fluctuaciones a nivel de carácter en formas de ancho completo/medio y espaciado (36 de 100 muestras difirieron de la versión completa), aunque sin degradación sistemática observada.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; como todo modelo generativo aplicado a OCR, conviene validar las salidas en documentos críticos.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución correspondiente a OpenDataLab como autor del modelo original.
- Este repositorio es una conversión cuantizada, no un modelo nuevo; la responsabilidad de la capacidad de parsing recae en el modelo base de OpenDataLab.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/MinerU2.5-Pro-2605-1.2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B
- Informe técnico (arXiv): https://arxiv.org/abs/2604.04771
- ModelScope: https://modelscope.cn/models/42ailab/MinerU2.5-Pro-2605-1.2B-GGUF
- Sitio de 42model: https://42model.com
- Sitio de 42ailab: https://42ailab.com
- README en chino: https://huggingface.co/42ailab/MinerU2.5-Pro-2605-1.2B-GGUF/blob/main/README_zh.md
