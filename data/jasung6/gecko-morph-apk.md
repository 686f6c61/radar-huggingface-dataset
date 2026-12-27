# Jasung6/gecko-morph-apk

## Resumen

El repositorio `Jasung6/gecko-morph-apk` no contiene un modelo de inteligencia artificial, sino la distribución empaquetada de una aplicación Android. Concretamente, aloja un APK firmado y un AAB de una app llamada 밀웜마켓 (antes centrada en el reconocimiento de morfos de gecko crestado), en su versión 2.2.4, con `versionCode 21`. El repositorio ocupa 3.0 GB, aunque el APK principal declarado pesa 154.373.464 bytes (unos 147,2 MiB).

La autoría corresponde al usuario de Hugging Face Jasung6, y la model card está redactada en coreano. La app incluye funcionalidades como un lector de morfos basado en IA en el dispositivo (40 morfos, con ranking de los 10 primeros), una calculadora de morfos con 20 morfos fotorrealistas y modo criador con motor genético de 8 loci, una incubadora 3D con puertas de cristal translúcidas, gestión de individuos con SQLite y copias JSON/CSV, una comunidad con tablón de anuncios y un glosario de 60 términos.

La relevancia de esta entrada para quien evalúa modelos es limitada: el propio autor indica que los repositorios de modelos originales (`Jasung6/gecko-morph-v10` a `Jasung6/gecko-morph-v14`) son privados y que este repositorio público no contiene pesos del modelo, código fuente ni claves de firma. Por tanto, no hay información técnica publicada sobre arquitectura, parámetros, contexto o licencia del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card esta en coreano; la app se presenta en coreano) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene APK y AAB, no pesos de modelo) |

Otros datos operativos del repositorio:

| Parametro | Valor |
|---|---|
| ID del repositorio | Jasung6/gecko-morph-apk |
| Tamano del repositorio | 3.0 GB |
| Tamano del APK declarado | 154.373.464 bytes (aprox. 147,2 MiB) |
| Version | v2.2.4 (versionCode 21, versionName 2.2.4) |
| SHA-256 del APK | 109230d3693be97d3bb9d95d5c467d1cfe195eb019b43befde03dc57d6d9d935 |
| Plataforma | Android 7.0 (API 24) o superior, arm64-v8a |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo que ejecuta la función de "AI 판독기" (lector de IA) en el dispositivo. La model card no describe tipo de red (transformer, CNN u otro), número de parámetros, tokens de entrenamiento, composición del dataset ni si hubo ajuste por RLHF o DPO.

El autor indica explícitamente que los repositorios de modelos originales (`Jasung6/gecko-morph-v10` hasta `Jasung6/gecko-morph-v14`) son privados y que este repositorio público no incluye pesos del modelo, código fuente ni claves de firma. La única información funcional es que la app ofrece "40모프 온디바이스 AI 판독(상위 10위)", es decir, clasificación en dispositivo de 40 morfos con devolución de los 10 resultados más probables.

Además, la aplicación incorpora un motor genético de 8 loci (mezcla de la versión anterior v1.7) para el cálculo de cruces, con cuadros de Punnett por locus y cálculo inverso de objetivo (12 morfos objetivo, con selección de individuo). No se describe qué algoritmo o modelo se emplea para el reconocimiento de imágenes.

## Capacidades

- Clasificación de imágenes en dispositivo: identificación de morfos de gecko crestado entre 40 clases, mostrando los 10 resultados principales.
- Calculadora de morfos con 20 morfos fotorrealistas y dos modos: principiante (selección por tarjetas fotográficas) y criador (genotipo, heterocigosis y cuadros de Punnett).
- Motor genético con 8 loci, recomendación de alternativas seguras, cuadros de Punnett por locus y cálculo inverso de morfo objetivo (12 morfos objetivo).
- Exportación de la imagen de resultado en PNG de 1080×1350 con marca de agua de 밀웜마켓.
- Incubadora 3D con puertas de cristal translúcidas y 8 compartimentos de huevos en rejilla 4×2.
- Gestión de individuos con base de datos SQLite y copias de seguridad en JSON y CSV.
- Comunidad: me gusta, ordenación por popularidad, 4 tipos de tablón, propuestas de precio y publicaciones fijadas (PIN).
- Aviso y casilla de verificación legal sobre CITES y listas blancas al publicar anuncios de cesión.
- Cuestionario diario de morfos con rotación de 24 preguntas y contador de aciertos consecutivos.
- Glosario de 60 términos.
- Interfaz Feedle Light y banner de AdMob.
- La app está en coreano.

## Casos de uso

- Identificación asistida de morfos en dispositivo: un aficionado fotografía un ejemplar y obtiene las 10 clases más probables entre 40 morfos sin depender de conectividad, lo que resulta adecuado porque el etiquetado se ejecuta localmente y el repo entrega un APK instalable directamente.
- Planificación de cruces para principiantes: selección de dos progenitores mediante tarjetas fotográficas y obtención de probabilidades del bebé, avisos de heterocigosis, baterías de aviso sobre combinaciones letales o de precaución y consejos de cría.
- Planificación de cruces para criadores: uso del motor genético de 8 loci con cuadros de Punnett por locus y cálculo inverso de objetivo para elegir combinaciones que maximicen la probabilidad de alcanzar uno de los 12 morfos objetivo.
- Gestión de colecciones: registro de individuos en SQLite con copias en JSON y CSV para migrar entre dispositivos o llevar un histórico de cría.
- Compraventa y cesión con cumplimiento normativo: publicación de anuncios en la comunidad con casilla de verificación y aviso sobre CITES y listas blancas, útil para reducir el riesgo de transacciones no conformes.
- Formación de nuevos aficionados: cuestionario diario de 24 preguntas en rotación con racha de aciertos y glosario de 60 términos para fijar vocabulario de morfos y genética.
- Simulación visual de incubación: incubadora 3D con 8 compartimentos para representar la puesta y abrir o cerrar la puerta de cristal, útil como recurso demostrativo en contenido divulgativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no reporta precisión, cobertura, latencia ni consumo de memoria de la función de reconocimiento en dispositivo. Tampoco se han publicado métricas del motor genético (por ejemplo, exactitud de predicción de probabilidades frente a cruces reales) ni del clasificador de 40 morfos.

## Requisitos de hardware

- VRAM: no aplica directamente; se trata de una aplicación Android, no de un modelo servido en GPU.
- Plataforma objetivo: Android 7.0 (API 24) o superior, arquitectura arm64-v8a.
- Almacenamiento: el APK declarado ocupa 154.373.464 bytes (aprox. 147,2 MiB); el repositorio completo ocupa 3.0 GB.
- Memoria RAM y cómputo en dispositivo: no disponibles (la model card no detalla el coste del lector de IA en dispositivo).
- Opciones de despliegue: instalación directa del APK o subida del AAB a Google Play; no se documentan opciones tipo vLLM, llama.cpp, Ollama o TGI porque no se distribuyen pesos de modelo.
- Latencia y throughput: no disponibles.
- Verificación de integridad: SHA-256 del APK 109230d3693be97d3bb9d95d5c467d1cfe195eb019b43befde03dc57d6d9d935.

## Comparativa con modelos similares

No disponible. El repositorio no distribuye un modelo, sino un APK y un AAB; no hay datos de arquitectura, parámetros ni benchmarks que permitan comparar con modelos de la misma categoría.

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jasung6/gecko-morph-apk | APK/AAB de aplicacion Android | no disponible | no disponible | no disponible | Publico (aprox. 0 descargas) |
| Jasung6/gecko-morph-v10 a v14 | Repositorios de modelo (segun la model card) | no disponible | no disponible | no disponible | Privados |

## Limitaciones y advertencias

- Naturaleza del repositorio: contiene un APK y un AAB, no un modelo; no hay pesos, código fuente ni claves de firma. El autor lo indica de forma explícita.
- Modelos base privados: los repositorios `Jasung6/gecko-morph-v10` a `Jasung6/gecko-morph-v14` son privados, por lo que no se puede auditar ni reproducir el modelo subyacente.
- Licencia no disponible: la ausencia de licencia declarada impide determinar condiciones de uso comercial, redistribución o modificación de la aplicación y, en particular, del APK firmado.
- Sin datos de evaluación: no hay métricas de precisión del clasificador de 40 morfos ni del motor genético; el riesgo de errores de clasificación en condiciones de iluminación, pose o morfos poco representados no está cuantificado.
- Idiomas: la interfaz y la documentación están en coreano; no hay evidencia de localización a otros idiomas.
- Alcance muy específico: la aplicación se limita a morfos de gecko crestado y a su marco legal (CITES y listas blancas), según el contexto coreano; no es extrapolable a otras especies ni a otras jurisdicciones sin verificación.
- Riesgo de enlaces obsoletos: el propio autor advierte de que el enlace de GitHub Pages (`https://leeeee9.github.io/gecko-ranking/gecko-morph.apk`) puede apuntar a una versión anterior del APK; conviene verificar versión y SHA-256 tras la descarga.
- Dependencias comerciales: la app integra banners de AdMob y admite propuestas de precio en la comunidad; conviene revisar implicaciones de privacidad y monetización antes de un despliegue o distribución.
- Publicidad y contenido de terceros: el repositorio registra 0 descargas y 0 likes; no hay evidencia de uso ni validación por parte de la comunidad.
- No usar este repositorio como fuente para evaluar un modelo de IA: no aporta información técnica sobre arquitectura, entrenamiento ni rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jasung6/gecko-morph-apk
- Descarga directa del APK: https://huggingface.co/Jasung6/gecko-morph-apk/resolve/main/gecko-morph.apk?download=true
- Politica de privacidad de la app: https://leeeee9.github.io/gecko-ranking/privacy-gecko-morph.html
- Enlace antiguo de GitHub Pages para el APK: https://leeeee9.github.io/gecko-ranking/gecko-morph.apk
- Instagram del autor (피딩앤케어): https://www.instagram.com/feedingncare/
