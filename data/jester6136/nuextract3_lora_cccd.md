# jester6136/nuextract3_lora_cccd

## Resumen

El modelo `jester6136/nuextract3_lora_cccd` es un adaptador LoRA publicado por el usuario jester6136 sobre el modelo base `numind/NuExtract3`, orientado a la extracción estructurada de información de documentos de identidad vietnamitas (CCCD/CMND, es decir, tarjeta de ciudadanía y carné de identidad) y su salida en formato JSON. El adaptador tiene rango 16 y alpha 16, y se distribuye en formato PEFT con pesos safetensors, con un tamaño de repositorio de aproximadamente 0,1 GB.

El problema que resuelve es la digitalización de campos de documentos de identidad escaneados en vietnamita: número de documento, tipo de documento, nombre completo, fecha de nacimiento, sexo, lugar de origen, dirección de residencia permanente, fecha de emisión, lugar de emisión y fecha de caducidad. Está pensado para servirse con vLLM mediante el parámetro `--lora-modules`, lo que permite cargar el adaptador junto al modelo base.

Es relevante ahora porque el ecosistema de extracción de documentos con modelos pequeños y adaptadores LoRA permite desplegar pipelines de digitalización con un coste de VRAM bajo, sin necesidad de entrenar un modelo completo. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y el propio autor advierte de que los campos de nombre completo y dirección permanente obtienen una precisión del 86,0% y 84,7% respectivamente, por lo que se recomienda revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `numind/NuExtract3`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA con rango 16 y alpha 16; el repo ocupa 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 16 sobre `numind/NuExtract3`, un modelo de extracción de información estructurada. La arquitectura del modelo base (transformer denso, Mixture of Experts o híbrida) no se detalla en la información disponible, y tampoco se publican detalles sobre la configuración de capas afectadas por el adaptador.

Respecto a los datos de entrenamiento, el autor indica que el conjunto de datos de entrenamiento es privado y no se publica. Las etiquetas de referencia se generaron con un modelo y no fueron verificadas por una persona, lo que introduce un riesgo de sesgo en las anotaciones. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni el número de tokens o ejemplos empleados. El adaptador se orienta a una tarea y un idioma concretos (extracción de campos de CCCD/CMND en vietnamita), lo que sugiere un ajuste supervisado específico sobre el modelo base.

## Capacidades

- Extracción de información estructurada de documentos de identidad vietnamitas (CCCD y CMND) en formato JSON.
- Relleno de una plantilla JSON proporcionada por el usuario en el parámetro `chat_template_kwargs.template`, con campos como `GiayToTuyThan`, `SoGiayTo`, `LoaiGiayTo`, `HoVaTen`, `NgaySinh`, `GioiTinh`, `QueQuan`, `NoiThuongTru`, `NgayCap`, `NoiCap` y `CoGiaTriDen`.
- Restricción de valores mediante listas cerradas para campos como `LoaiGiayTo` ("Căn cước công dân", "Căn cước", "Chứng minh nhân dân") y `GioiTinh` ("Nam", "Nữ").
- Copia literal (*verbatim*) de cadenas para campos como `SoGiayTo`, `HoVaTen`, `NgaySinh`, `QueQuan`, `NoiThuongTru`, `NgayCap`, `NoiCap` y `CoGiaTriDen`.
- Soporte de despliegue con vLLM como módulo LoRA (`--lora-modules`).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se declara vietnamita.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles (el adaptador opera sobre el modelo base, y no se documenta si este acepta entrada de imagen).

## Casos de uso

- Onboarding de clientes en entidades financieras: el adaptador extrae nombre, fecha de nacimiento, sexo y número de documento a JSON, lo que permite precargar el expediente de una persona a partir de una foto o escaneo de su CCCD. El autor recomienda revisión humana en los campos de precisión inferior, como el nombre completo.
- Verificación de identidad en procesos KYC: a partir de los campos `SoGiayTo`, `NgayCap`, `NoiCap` y `CoGiaTriDen`, un sistema puede comprobar la vigencia del documento y contrastar la vigencia temporal con la fecha de captura.
- Digitalización de archivos históricos de documentos de identidad: el campo `LoaiGiayTo` acepta tanto CCCD como CMND, lo que permite procesar fondos documentales con ambos formatos de tarjeta y filtrar por tipo en el análisis posterior.
- Automatización de formularios para entidades públicas o de servicios: el JSON estructurado puede mapearse directamente a los campos de una solicitud o ficha de registro, reduciendo la captura manual a la revisión de los datos devueltos.
- Extracción de lugar de origen y residencia permanente para estudios demográficos: los campos `QueQuan` y `NoiThuongTru` permiten normalizar direcciones en un análisis posterior, siempre que se asuma la precisión del 84,7% en dirección permanente.
- Integración en un servicio de inferencia con vLLM: el adaptador se carga con `--lora-modules` sobre el modelo base, lo que permite compartir el mismo proceso de vLLM con otros adaptadores LoRA y servir la extracción con un coste de VRAM adicional reducido.
- Procesamiento por lotes de expedientes escaneados: para conjuntos grandes, la salida JSON homogénea simplifica la carga en una base de datos o un pipeline ETL, marcando los campos críticos para verificación manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de campos (field accuracy) | 94,4% (1151/1219 campos) |
| Tamaño del conjunto de evaluación | 142 tarjetas no vistas en entrenamiento |
| Precisión de nombre completo (HoVaTen) | 86,0% |
| Precisión de dirección permanente (NoiThuongTru) | 84,7% |

No se han publicado más resultados de benchmarks en la información disponible. El autor señala que las etiquetas de referencia se generaron con un modelo y no fueron verificadas por una persona, por lo que las cifras anteriores deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el tamaño del repositorio es de 0,1 GB, y el requisito dominante es el del modelo base `numind/NuExtract3`, sobre el que no se publican datos de VRAM en la información disponible.
- GPU recomendadas: no disponibles; el despliegue documentado se realiza con vLLM, que requiere GPU NVIDIA con memoria suficiente para el modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--lora-modules` es la vía documentada por el autor. Las opciones de llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jester6136/nuextract3_lora_cccd | LoRA r=16 sobre NuExtract3 | No disponible | 94,4% de precisión de campos (142 tarjetas fuera de entrenamiento) | No disponible | Hugging Face, 0 descargas |
| numind/NuExtract3 | No disponible | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Otros adaptadores de extracción de documentos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado alternativas comparables en la información disponible más allá del propio modelo base; no se dispone de datos de parámetros, contexto ni licencia de `numind/NuExtract3` en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base está especializado en vietnamita y el adaptador solo cubre tarjetas CCCD/CMND vietnamitas; no hay datos sobre sesgos demográficos.
- Riesgo de alucinación: las etiquetas de referencia se generaron con un modelo y no fueron verificadas por personas, por lo que el adaptador puede reproducir errores sistemáticos de esas etiquetas.
- Precisión insuficiente en campos clave: nombre completo (86,0%) y dirección permanente (84,7%) requieren revisión por una persona, según el propio autor.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; solo se declara soporte de vietnamita.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si el uso comercial está permitido. Debe consultarse con el autor o el propietario del modelo base antes de desplegarlo en producción.
- Datos de entrenamiento privados: el conjunto de entrenamiento no se publica, lo que dificulta la auditoría de la distribución de datos ni un análisis de potenciales sobreajustes.
- Madurez del artefacto: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 28 de diciembre de 2026; no existen pruebas externas de su comportamiento en producción.
- Formato de entrada: el adaptador está orientado a servir la plantilla JSON via `chat_template_kwargs.template`; no se documenta su comportamiento con plantillas alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/jester6136/nuextract3_lora_cccd
- Modelo base: https://huggingface.co/numind/NuExtract3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
