# desert-ant-labs/toxic

## Resumen

Toxic es un modelo de clasificación de texto desarrollado por Desert-Ant Labs, especializado en la detección de discurso de odio, lenguaje abusivo y amenazas en entornos de moderación de contenido. Se distribuye como un clasificador multilingüe (35 idiomas) diseñado para ejecutarse en el dispositivo (*on-device*), sin que el texto salga del hardware del usuario, lo que lo hace adecuado para aplicaciones de mensajería, redes sociales y plataformas que requieren privacidad.

El modelo no genera texto: devuelve probabilidades para tres cabeceras de contenido (`HATEFUL`, `ABUSIVE`, `THREAT`) y ocho cabeceras de objetivo protegido (`RACE`, `RELIGION`, `NATIONAL_ETHNIC_ORIGIN`, `SEXUAL_ORIENTATION`, `GENDER`, `DISABILITY`, `AGE`, `OTHER`), permitiendo no solo marcar contenido tóxico sino identificar contra qué grupo se dirige. Está empaquetado en un formato propio ("Ant Kernels") y cuenta con SDKs para Swift, Kotlin y JavaScript/TypeScript, cubriendo iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

Su relevancia actual radica en la combinación de moderación multilingüe, baja latencia (2,52 ms en un iPhone 17 Pro para un mensaje corto) y ejecución local, orientada a pipelines de moderación en tiempo real antes de publicar contenido. El estado del modelo es Beta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto con cabeceras multiples; grafo Core ML / Ant Kernels) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (aproximadamente 80 palabras) por ventana; textos largos mediante ventanas solapadas |
| Tipos de cuantizacion | Tabla de embeddings en 4 bits; capas en 8 bits |
| Idiomas soportados | 35 idiomas (ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh) |
| Licencia | desert-ant-labs-source-available (licencia de codigo disponible; enlace en la model card) |
| Formato de pesos | Ant Kernels (`ant/toxic.antk`), grafo Core ML, tabla binaria `toxic_table.bin`, tokenizador binario `toxic_tokenizer.bin`, metadatos JSON |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del clasificador (tipo de red, número de capas, dimensión de embeddings) ni el proceso de entrenamiento (datos, número de tokens, métodos de ajuste como RLHF o DPO). Lo que sí se documenta es la representación de inferencia: un grafo exportado a Core ML en Apple y a "Ant Kernels" (con extensión `.antk`) para el resto de plataformas, donde la tabla de embeddings se almacena en 4 bits y las capas en 8 bits. El paquete completo de pesos ronda los 95 MB para el grafo y la tabla combinados, con una tabla binaria separada de 50 MB y un tokenizador de 9,4 MB.

La única innovación técnica documentada es el esquema de ventana deslizante solapada para textos largos: el modelo analiza fragmentos de 128 tokens y asigna al texto completo la puntuación máxima de cualquiera de sus ventanas. También se expone un parámetro de umbral por cabecera, con valores por defecto elegidos sobre texto de validación, que permite ajustar la sensibilidad de detección.

## Capacidades

- Clasificación de toxicidad con tres cabeceras de contenido: `HATEFUL` (incitación al odio o violencia contra un grupo), `ABUSIVE` (lenguaje insultante o degradante, dirigido o no) y `THREAT` (amenaza de violencia).
- Identificación del grupo objetivo en textos de odio mediante ocho cabeceras: raza, religión, origen nacional o étnico, orientación sexual, género, discapacidad, edad y otros.
- Salida con probabilidades en el rango 0-1 por cabecera, umbrales aplicados y lista de cabeceras activadas, ordenadas por puntuación.
- Multilingüe: 35 idiomas, entre ellos español, inglés, chino, árabe, hindi, japonés, coreano y la mayoría de lenguas europeas.
- Ejecución 100 % local en el dispositivo, sin transmisión de texto a servidores.
- Procesamiento de textos largos por ventanas solapadas de 128 tokens.
- SDK nativo en Swift (con uso del Neural Engine de Apple), Kotlin (Android) y JavaScript/TypeScript (navegador vía WebAssembly y Node con builds precompilados para linux-x64, linux-arm64 y darwin-arm64).
- Cancelación de análisis en curso mediante la cancelación de la tarea (en Swift lanza `CancellationError`).
- No es un modelo generativo: no redacta, resume ni responde texto.

## Casos de uso

- Moderación previa a la publicación en redes sociales y foros: el modelo puntúa cada mensaje antes de servirlo y permite retener o avisar al autor si `HATEFUL`, `ABUSIVE` o `THREAT` superan el umbral configurado.
- Filtrado de comentarios en aplicaciones móviles de mensajería: al ejecutarse en el dispositivo (Neural Engine en Apple, WebAssembly en navegador), el texto no abandona el teléfono, lo que encaja con requisitos de privacidad y con normativas de protección de datos.
- Triaje de spam y abuso en formularios de contacto o correo: la baja latencia (2,52 ms en iPhone 17 Pro) permite clasificar en el mismo hilo de captura sin bloquear la interfaz.
- Detección de amenazas en sistemas de atención al cliente: la cabecera `THREAT` puede derivar conversaciones hacia revisión humana o escalar a equipos de seguridad.
- Señalización de discurso de odio por colectivo protegido en herramientas de auditoría de contenidos: las ocho cabeceras de objetivo permiten agregar estadísticas sobre qué colectivos reciben más ataques en un idioma o comunidad concreta.
- Integración en pipelines de moderación de contenido editorial o de plataformas UGC en servidor: el subpath `/native` de Node permite ejecutar el modelo en Linux y macOS dentro de servicios backend.
- Aviso en tiempo real al usuario antes de enviar un mensaje ("¿seguro que quieres publicar esto?"): el modelo puede consultarse en el cliente mientras el usuario escribe, con umbrales ajustados para reducir falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No obstante, la model card indica una latencia de 2,52 ms para un mensaje corto en un iPhone 17 Pro.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete de pesos ocupa aproximadamente 95 MB (grafo y tabla en cuantización mixta 4/8 bits), más 50 MB de tabla binaria y 9,4 MB de tokenizador.
- Inferencia en Apple: Neural Engine (por defecto), con opción de otras unidades de cómputo mediante `computeUnits:`.
- Inferencia en Android, Linux, Windows y Node: kernels propios ("Ant Kernels"); en navegador, WebAssembly.
- GPU dedicadas recomendadas: no disponibles (el modelo está pensado para dispositivos de borde y CPU/NPU, no para centros de datos).
- Compatibilidad con GPU de consumo: no aplica tal como se distribuye (el despliegue es móvil, escritorio y navegador mediante los SDK).
- Opciones de despliegue: SDK oficial de Swift (paquete `desert-ant-core` v7.1.1), Kotlin (`ai.desertant:toxic` con BOM 7.1.1), npm `@desert-ant-labs/toxic` (navegador y `/native` para Node). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia de referencia: 2,52 ms por mensaje corto en iPhone 17 Pro.
- Plataformas soportadas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Estado | Licencia | Notas |
|---|---|---|---|---|---|---|
| desert-ant-labs/toxic | Clasificador multietiqueta on-device | 35 | 128 tokens por ventana | Beta | desert-ant-labs-source-available | Incluye cabeceras de grupo objetivo; latencia 2,52 ms en iPhone 17 Pro |
| Alternativas de clasificación de toxicidad | No disponible | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- Estado Beta: el propio autor lo etiqueta como Beta, por lo que la API y los umbrales pueden cambiar entre versiones (la versión actual de pesos es v0.2.3).
- Riesgo de falsos positivos y negativos en contenido sarcástico, ironía o lenguaje recuperado (reapropiación de insultos), no cuantificado en la documentación disponible.
- Ventana de 128 tokens (unas 80 palabras): en textos largos la puntuación final es el máximo de las ventanas, lo que puede sobreclasificar si una única ventana contiene un fragmento ambiguo.
- La cabecera `OTHER` de grupo objetivo agrupa categorías no cubiertas por las siete restantes, por lo que su semántica es menos precisa.
- Dependencia de umbrales: los valores por defecto se eligieron sobre texto de validación, pero el equilibrio entre sensibilidad y precisión debe reajustarse para cada caso de uso.
- Licencia "desert-ant-labs-source-available" (fuente disponible), no una licencia abierta estándar: los términos de uso comercial deben revisarse en el enlace de licencia antes de emplear el modelo en producción.
- Los pesos se descargan desde Hugging Face en el primer uso y se cachean; la primera ejecución requiere conectividad salvo distribución previa.
- El tokenizador compartido que describe la model card queda truncado en la información proporcionada, por lo que no se puede confirmar la integridad de los archivos del repositorio.
- No se documentan sesgos por idioma ni diferencias de rendimiento entre los 35 idiomas soportados.
- No es un modelo generativo: no puede explicar decisiones ni generar justificaciones basadas en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/toxic
- Pesos v0.2.3: https://huggingface.co/desert-ant-labs/toxic/tree/v0.2.3
- Demo: https://desertant.com/models/toxic/
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descarga y cacheado de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Paquete npm: https://www.npmjs.com/package/@desert-ant-labs/toxic
