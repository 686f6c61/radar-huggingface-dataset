# inclusionAI/AI-Transparency

## Resumen

Este repositorio de Hugging Face, publicado por inclusionAI bajo el identificador inclusionAI/AI-Transparency, no contiene un modelo de inteligencia artificial sino un conjunto de documentación sobre transparencia de contenidos de entrenamiento. En concreto, reúne resúmenes públicos de los datos y contenidos usados para entrenar distintas versiones de la familia de modelos Ant Ling (Ling-2.0 a Ling-3.3-flash, Ring-2.0 a Ring-2.6, Ming-Omni, Ming-UniAudio y Ming-UniVision).

El material está estructurado siguiendo la plantilla pública de resumen de contenidos de entrenamiento asociada al artículo 53(1)(d) del Reglamento (UE) 2024/1689 (Reglamento de Inteligencia Artificial), de modo que sirve para que desarrolladores e investigadores puedan evaluar la procedencia y composición de los datos de entrenamiento de cada versión identificada. Cada documento en PDF cubre únicamente los nombres y versiones de modelo que aparecen explícitamente en él.

Su relevancia es normativa y de auditoría más que técnica: no aporta pesos, datasets ni fichas de capacidades, y el repositorio ocupa 0.0 GB, lo que confirma que solo contiene documentación. Para obtener capacidades, instrucciones de uso, limitaciones y licencia de cada modelo es necesario consultar el repositorio específico del modelo correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentación, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (según los metadatos del repositorio) |
| Licencia | no disponible |
| Formato de pesos | no aplica: repo de tamaño 0.0 GB sin artefactos de pesos; contiene PDFs de documentación |

## Arquitectura y entrenamiento

No hay información sobre arquitectura en el material disponible. El repositorio no publica pesos ni detalles de diseño de red, y la model card indica explícitamente que contiene documentación y no pesos de modelo ni datasets de entrenamiento.

Lo que sí documenta son resúmenes de contenido de entrenamiento para las versiones siguientes: Ling-2.0 (incluye Ling 1T, Ling-flash 2.0 y Ling-mini-2.0), Ling-2.5, Ling-2.6-1T (incluye Ling-2.6-flash y Ling-2.6-1T), Ling-3.0 LLM (incluye Ling-3.0-flash, Ling-3.0-tiny y Ling-3.0-flash-fin), Ling-3.0-flash-VL, Ling-3.1-flash, Ling-3.3-flash, Ring-2.0 (incluye Ring 1T, Ring-flash 2.0 y Ring-mini-2.0), Ring-2.5-1T, Ring-2.6-1T, Ming-Omni (incluye Ming-flash-omni-preview y Ming-flash-omni-2.0), Ming-UniAudio-16B-A3B y Ming-UniVision-16B-A3B. No se detalla el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Publicación de resúmenes de contenido de entrenamiento conformes al artículo 53(1)(d) del Reglamento (UE) 2024/1689 para 13 documentos que cubren las familias Ling, Ring y Ming.
- Descarga de cada resumen en PDF mediante enlaces directos incluidos en la model card.
- Identificación explícita del alcance documental: cada PDF cubre solo los nombres y versiones que cita, y no se extiende por pertenencia a una colección o por sufijos de cuantización.
- Documentación bilingüe a nivel de metadatos (en, zh).
- Trazabilidad de versiones mediante el historial de commits del repositorio: la versión y fecha de actualización del PDF identifican el documento, aunque la fecha interna del PDF no debe interpretarse como prueba de su primera publicación en línea.
- No incluye generación de texto, razonamiento, código, visión, audio, tool calling, soporte de agentes ni otras capacidades de inferencia: no hay pesos en el repositorio.

## Casos de uso

- Auditoría de cumplimiento normativo: un equipo legal o de compliance puede descargar el PDF correspondiente a la versión concreta que usa en producción (por ejemplo, Ling-3.1-flash) y verificar el nivel de detalle reportado sobre contenidos de entrenamiento frente a los requisitos del artículo 53(1)(d).
- Due diligence de proveedor: al evaluar a inclusionAI/Ant Ling como proveedor de un modelo base, este repositorio permite obtener rápidamente la documentación de transparencia sin acceder a los repositorios de pesos.
- Registro documental interno: las organizaciones que despliegan modelos de la familia Ling, Ring o Ming pueden archivar los PDFs como evidencia en su inventario de sistemas de IA.
- Investigación académica sobre transparencia: los resúmenes sirven como material de estudio comparado sobre cómo distintos proveedores documentan contenidos de entrenamiento a nivel de versión.
- Verificación de alcance ante confusiones de nomenclatura: el documento aclara que pertenecer a una colección, compartir nombre de familia o llevar un sufijo de cuantización no amplía el alcance del resumen, lo que ayuda a evitar interpretaciones erróneas en revisiones técnicas.
- Punto de contacto y trazabilidad: el repositorio enlaza a la página oficial de contacto del proveedor (developer.ant-ling.com) para resolver dudas sobre los documentos, útil en procesos formales de consulta con el proveedor.
- Seguimiento de actualizaciones: mediante el historial de commits se puede detectar cuándo se revisan los resúmenes publicados y qué versiones nuevas se incorporan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye datos de evaluación de capacidades, y no es aplicable hablar de rendimiento de inferencia al no contener pesos.

## Requisitos de hardware

- VRAM para inferencia: no aplica. El repositorio contiene únicamente PDFs de documentación y ocupa 0.0 GB.
- GPU recomendadas: no disponible; no hay modelo ejecutable en este repositorio.
- Ejecución en GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica a este repositorio. Para cada modelo concreto (Ling, Ring, Ming) debe consultarse su repositorio específico.
- Latencia y throughput: no disponible.
- Consumo en cliente: únicamente ancho de banda y espacio de disco para descargar los PDFs, insignificantes frente a cualquier peso de modelo.

## Comparativa con modelos similares

No se conocen repositorios de transparencia equivalentes en la información proporcionada, por lo que no es posible una comparativa con datos verificables. Como referencia estructural, este repositorio se organiza según la plantilla pública de resumen de contenidos de entrenamiento del artículo 53(1)(d) del Reglamento (UE) 2024/1689, que otros proveedores pueden adoptar de forma similar; no se dispone de datos sobre esos otros proveedores en el material facilitado.

| Aspecto | inclusionAI/AI-Transparency | Alternativas comparables |
|---|---|---|
| Tipo de repositorio | Documentación de transparencia (PDFs) | no disponible |
| Modelos cubiertos | 13 documentos: familias Ling, Ring y Ming | no disponible |
| Pesos incluidos | No | no disponible |
| Idiomas de metadatos | en, zh | no disponible |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuración, por lo que no debe usarse como sustituto del repositorio del modelo que se quiera evaluar.
- Los resúmenes no distribuyen los datos de entrenamiento subyacentes ni conceden derechos sobre contenido de terceros.
- El alcance de cada PDF está limitado a los nombres y versiones que identifica; un nombre de familia, la pertenencia a una colección o un sufijo de cuantización no amplían ese alcance.
- La existencia de estos documentos no constituye certificación, aval de una autoridad ni declaración de que todos los modelos de la organización inclusionAI estén cubiertos.
- La fecha impresa dentro de un PDF no debe interpretarse como prueba de la fecha de primera publicación en línea; para ello hay que consultar el historial de commits del repositorio.
- La licencia no figura en los metadatos; las condiciones de uso comercial deben consultarse en el repositorio del modelo concreto.
- No hay información sobre sesgos, alucinación o limitaciones de contexto e idioma del comportamiento de los modelos, dado que el repositorio solo documenta contenido de entrenamiento.
- El repositorio registra 0 descargas y 11 likes en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria del material.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inclusionAI/AI-Transparency
- Página oficial de contacto del proveedor: https://developer.ant-ling.com/zh-CN/docs/contact/
- Documentos PDF citados en la model card (rutas relativas dentro del repositorio): Ling-2.0_TDS-Summary.pdf, Ling-2.5_TDS-Summary.pdf, Ling-2.6_TDS-Summary.pdf, Ling-3.0-LLM_TDS-Summary.pdf, Ling-3.0-VL_TDS-Summary.pdf, Ling-3.1_TDS-Summary.pdf, Ling-3.3_TDS-Summary.pdf, Ring-2.0_TDS-Summary.pdf, Ring-2.5_TDS-Summary.pdf, Ring-2.6_TDS-Summary.pdf, Ming-Omni_TDS-Summary.pdf, Ming-UniAudio_TDS-Summary.pdf, Ming-UniVision_TDS-Summary.pdf
- Papers, blogs, demos y repositorios adicionales: no disponible en la información proporcionada.
