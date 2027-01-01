# HanzoHuang/MiniCPM5-1B-RKNN3

## Resumen

MiniCPM5-1B-RKNN3 es una conversión experimental del modelo base MiniCPM5-1B de OpenBMB, publicada por el usuario HanzoHuang, orientada a la inferencia en los NPU de Rockchip RK3572 y RK1820. Se trata de un modelo de generación de texto de 1.000 millones de parámetros aproximadamente, cuantizado en formato W4A16 con grupos de 32, y empaquetado en directorios separados por plataforma con grafo, pesos, tokenizador y tabla de embeddings.

El problema que resuelve es la ejecución local de un modelo de lenguaje conversacional en hardware de borde de Rockchip, usando el flujo RKNN3 Toolkit 1.2.0 y RKLLM3 Server 1.2.0. Es relevante en la fecha de publicación porque permite validar inferencia básica de un modelo de 1B en un SoC RK3572 con 4 GiB de memoria y en el acelerador PCIe RK1820 sobre RK3588, con un peso de repositorio de 1,6 GB.

El modelo conserva la licencia Apache 2.0 del modelo original. El autor advierte explícitamente de que se trata de artefactos para experimentos de texto y que no deben emplearse para control desatendido de dispositivos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base de tipo transformer) |
| Parámetros totales | Aproximadamente 1.000 millones (MiniCPM5-1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en las pruebas publicadas con runtime RKLLM3; la del modelo base no está disponible |
| Tipos de cuantización | W4A16 con grupos de 32; en RK1820 el exporter selecciona automáticamente W6A16 para la capa de salida del modelo de lenguaje |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Directorios con grafo RKNN3, pesos, tokenizador, tabla de embeddings y fichero SHA256SUMS; etiquetado en Hugging Face con los tags gguf y rknn3 |
| Hardware objetivo | RK3572 (4 GiB, driver nativo 1.1.3) y RK1820 (acelerador PCIe sobre RK3588, 8 nodos, ~2,43 GiB alocables) |
| Versiones de software | RKNN3 Toolkit 1.2.0 y RKLLM3 Server 1.2.0 |
| Tamaño del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base MiniCPM5-1B ni su proceso de entrenamiento. La ficha del autor corresponde a una conversión de cuantización, no a un modelo entrenado desde cero: los pesos provienen de `openbmb/MiniCPM5-1B` (commit `ac83f813ba7da263c51a9f3ec37c2072597e54af`) y se han convertido con RKNN3 Toolkit 1.2.0 y el Rockchip Model Zoo (commit `7f8c7d848448fa14cf16ba359ca98405c8bb94b5`).

La innovación técnica relevante de estos artefactos es el esquema de cuantización W4A16 con grupos de 32 para pesos, pensado para los NPU de Rockchip, junto con la exportación separada por plataforma: RK3572 y RK1820 tienen conversiones independientes, y en el caso de RK1820 el exportador eleva la capa de salida (language head) a W6A16. Cada directorio es autocontenido e incluye grafo, pesos, tokenizador y tabla de embeddings, con verificación de integridad mediante SHA256SUMS.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Respuestas cortas verificadas por el autor: "Paris" como capital de Francia, "8" para 3 + 5, "北京" como capital de China y "你好" para "hello".
- Conversación multi-turno básica con una ventana de contexto de 1024 tokens en el runtime empleado en las pruebas.
- Soporte experimental de llamadas a herramientas: el autor observa que en pruebas de Home Assistant el modelo genera argumentos de servicio incorrectos y que puede emitir llamadas a herramientas en preguntas no relacionadas. Esta capacidad no debe considerarse fiable.
- No se documentan capacidades de visión, audio, razonamiento extendido ni modo de pensamiento.

## Casos de uso

- Experimentación en hardware de borde con Rockchip RK3572: ejecutar un modelo de 1B en un SoC con 4 GiB de memoria para validar latencias reales de inferencia antes de pasar a producción; el autor reporta entre 0,24 y 0,72 segundos en respuestas cortas.
- Aceleración mediante RK1820 sobre RK3588: usar el acelerador PCIe con unos 2,43 GiB alocables para desplegar el modelo en un entorno embebido con capacidades de generación de texto moderadas.
- Pruebas de cuantización W4A16: comparar el impacto de la cuantización W4A16 grupo 32 frente a la W6A16 aplicada a la capa de salida en RK1820, evaluando degradación de calidad en preguntas sencillas.
- Respuestas cortas y tareas de clasificación o extracción muy acotada: la latencia reducida (0,05-0,24 segundos en RK1820) permite únicamente respuestas de baja longitud, con prompts bien acotados.
- Evaluación de tool calling en un entorno controlado y supervisado: como demo para medir la fiabilidad actual del soporte de funciones en este modelo, sabiendo que el autor documenta fallos en la generación de argumentos.
- Conformación de pipelines de prototipado en chino e inglés: por ejemplo, respuestas a preguntas frecuentes o generación de etiquetas cortas, evitando usos críticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta resultados cualitativos de inferencia y latencias en respuestas cortas:

| Hardware | Prueba | Resultado |
|---|---|---|
| RK3572 (4 GiB, driver nativo 1.1.3) | Inferencia de texto básica | Superada |
| RK3572 | Últimas tres llamadas HTTP locales (contexto 1024) | 0,72 / 0,24 / 0,29 segundos |
| RK1820 (PCIe sobre RK3588, 8 nodos, ~2,43 GiB) | Inferencia de texto básica | Superada |
| RK1820 | Últimas tres llamadas HTTP locales (contexto 1024) | 0,31 / 0,07 / 0,05 segundos |

Estos tiempos son individuales, de respuestas cortas e incluyen efectos de arranque. El autor excluye la combinación RK3572 con grafo y runtime 1.1, que falló durante la decodificación.

## Requisitos de hardware

- RK3572: 4 GiB de memoria, driver nativo 1.1.3, RKNN3 Toolkit 1.2.0 y RKLLM3 Server 1.2.0. La información no permite calcular o estimar una cifra de VRAM de forma fiable: el directorio RK3572/w4a16 es considerablemente más grande que los ~2,43 GiB alocables del RK1820, lo que sugiere que el despliegue en el SoC requiere la memoria del sistema. Confirmar con la documentación del fabricante antes de dimensionar.
- RK1820: acelerador PCIe sobre RK3588 con 8 nodos y unos 2,43 GiB alocables.
- No se documenta soporte para GPU de consumo (RTX 4090, etc.), A100, H100 ni ejecución con llama.cpp, vLLM, Ollama o TGI.
- Opciones de despliegue: RKLLM3 Server 1.2.0 con las librerías de runtime correspondientes. El autor enlaza RKLLM3 Docker para el empaquetado del entorno.
- Latencia medida: 0,72/0,24/0,29 s en RK3572 y 0,31/0,07/0,05 s en RK1820 para respuestas cortas. No se publica throughput ni latencia en contextos largos.

## Comparativa con modelos similares

| Modelo | Procedencia | Parámetros | Contexto | Licencia | Hardware objetivo | Estado |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-RKNN3 | HanzoHuang | ~1.000 M (cuantizado W4A16) | 1024 tokens en las pruebas | Apache 2.0 | RK3572, RK1820 | Experimental |
| MiniCPM5-1B | OpenBMB | ~1.000 M | No disponible | Apache 2.0 | GPU / CPU, genérico | Modelo base |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con otras conversiones para RKNN3 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso desaconsejado para control de dispositivos desatendido: el autor documenta argumentos de servicio incorrectos y llamadas a herramientas fuera de contexto en pruebas con Home Assistant.
- Riesgo de alucinación en tareas de razonamiento o tool calling: el modelo se presenta como experimental y solo se verificaron preguntas muy simples.
- Ventana de contexto limitada en las pruebas: 1024 tokens en el runtime empleado, lo que restringe el historial conversacional y las tareas de recuperación de información.
- Cobertura lingüística limitada a inglés y chino; el castellano no está entre los idiomas soportados.
- Dependencia estricta de versiones: RKNN3 Toolkit 1.2.0 y RKLLM3 Server 1.2.0 con las librerías de runtime correspondientes. La combinación 1.1 en RK3572 falló durante la decodificación.
- Verificación obligatoria de integridad: es necesario validar todos los ficheros de cada directorio con `sha256sum -c SHA256SUMS` antes de desplegar.
- Repositorio con pocas descargas y sin validación comunitaria: se recomienda tratar el artefacto como prototipo, no como componente de producción.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no repararía errores de cuantización ni problemas de compatibilidad de runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/MiniCPM5-1B-RKNN3
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Rockchip Model Zoo: https://github.com/airockchip/rknn3-model-zoo/tree/7f8c7d848448fa14cf16ba359ca98405c8bb94b5
- RKLLM3 Docker: https://github.com/Hanzo-Huang/rkllm3-docker
