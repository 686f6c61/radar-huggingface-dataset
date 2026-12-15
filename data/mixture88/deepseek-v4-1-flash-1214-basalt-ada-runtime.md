# mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Runtime

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt-Ada-Runtime es un repositorio de receta de despliegue e inferencia publicado por el usuario mixture88, no un modelo de pesos completo. Contiene parches de código fuente, tablas de inferencia y recetas de compilación para ejecutar el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 sobre un host Linux con dos GPU RTX 4090, mediante el runtime Basalt-Ada. El repositorio ocupa 0,1 GB y declara explícitamente que no incluye pesos base ni pesos de adaptador.

El interés técnico reside en que documenta un esquema de colocación de expertos (expert placement) para un modelo MoE, con cuatro modos de ejecución: full, mean85-rank3, mean85-rank2 y cd10. Los modos mean85 permiten sustitución calibrada de expertos en los rangos 4-6 (o 3-6) a cambio de fidelidad, mientras que cd10 aplica un adaptador Loop v2 con coeficiente de contraste oculto de 0,1. La configuración de referencia fija un contexto máximo de 1.048.576 posiciones, KV en FP8, ventana de especulación de 6 y 32 expertos de borrador por etapa con ranking DSpark.

Es relevante ahora porque ilustra las prácticas de despliegue de modelos MoE de gran tamaño en hardware de consumo de gama alta (dos RTX 4090) apoyándose en memoria de host y almacenamiento, con verificación de integridad por SHA-256 y compilación reproducible con CMake, Ninja y CUDA 13.0.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE según referencias a expertos; detalles no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones (máximo configurado en la receta) |
| Tipos de cuantizacion | KV en FP8 en la configuración de referencia; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos; referencia a packs AdaMix 2.5 y AdaMix 2.23) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 más allá de que se trata de un modelo con expertos (MoE), dado que la receta habla de "expert placement", "selección de seis expertos" y "expertos de borrador" en el contexto de decodificación especulativa. El runtime Basalt-Ada implementa una corrección de índice empaquetado (packed-index correction) en el modo full, que conserva los seis expertos seleccionados en una sola pasada.

Los modos mean85-rank3 y mean85-rank2 aplican una colocación calibrada de expertos que protege los tres o dos primeros rangos y permite sustitución calibrada en los rangos restantes (4-6 o 3-6), sacrificando fidelidad frente al objetivo a cambio de un posible mayor rendimiento de decodificación. El modo cd10 emplea Loop v2 con un coeficiente de contraste oculto de 0,1 y requiere un adaptador verificado (Loop v2, step 128) cuyos seis ficheros deben mantenerse juntos y verificarse por SHA-256. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto e inferencia sobre el modelo base DeepSeek-V4.1-Flash-1214 (capacidades concretas del base no detalladas en la información disponible).
- Decodificación especulativa con ventana de 6 y ranking DSpark con 32 expertos de borrador por etapa.
- Enrutamiento de expertos configurable mediante cuatro modos de ejecución (full, mean85-rank3, mean85-rank2, cd10).
- Servidor de inferencia local con API en loopback (puerto 8081) e interfaz web en loopback (puerto 18081).
- Soporte de contexto largo: hasta 1.048.576 posiciones configuradas, sujeto a memoria disponible y carga de trabajo.
- Verificación de integridad de packs y adaptadores mediante sumas SHA-256.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Despliegue local de un modelo MoE de gran tamaño en un host con dos RTX 4090: la receta proporciona los pasos de compilación, configuración y arranque del worker Basalt-Ada, con verificación previa de integridad y tests de paridad antes de inferir.
- Evaluación de compromisos fidelidad-rendimiento en enrutamiento de expertos: los modos mean85-rank3 y mean85-rank2 permiten medir el impacto de sustituir expertos en los rangos inferiores sobre la calidad de salida frente al modo full.
- Investigación en decodificación especulativa: la configuración con ventana de 6 y 32 expertos de borrador por etapa DSpark sirve como banco de pruebas para estudiar el rendimiento de decodificación especulativa en MoE.
- Procesamiento de documentos extensos: el contexto máximo configurado de 1.048.576 posiciones permite tareas de resumen o análisis sobre entradas muy largas, siempre que la memoria disponible lo permita.
- Reproducibilidad de builds de inferencia: el flujo con prepare.py, CMake 3.31.6, Ninja y CUDA 13.0.2, con verificación por SHA-256 y compilación desde un commit fijado, es adecuado para entornos que exigen trazabilidad de artefactos.
- Integración en pipelines de investigación con API local: el servidor expone API en loopback en el puerto 8081, lo que facilita conectar scripts de evaluación o aplicaciones locales sin exponer el servicio a la red.
- Pruebas de adaptadores y correcciones de índice: el modo cd10 con Loop v2 y el adaptador verificado permite validar matemáticamente la corrección mediante los tests ds41_loop_math antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: dos NVIDIA RTX 4090 (peer GPUs 0 y 1) según la receta de referencia.
- Almacenamiento: aproximadamente 391 GB para el pack AdaMix 2.5 y 373 GB para AdaMix 2.23; el worker usa memoria de host y almacenamiento junto con la memoria de GPU.
- Memoria: el worker utiliza memoria de host además de la VRAM; se recomienda confirmar capacidad para el pack, la caché del sistema operativo y el contexto. No se especifica VRAM exacta por modo.
- Entorno de compilación: Python 3.12+, Git, CMake 3.31.6, Ninja, CUDA 13.0.2 con compilador de host compatible (GCC 13 en el build original) y driver de NVIDIA.
- Despliegue: worker propio basalt compilado desde fuente; entorno Python gestionado con uv y caché offline; API en loopback:8081 y web en loopback:18081.
- Configuración de inferencia: una petición concurrente, contexto máximo de 1.048.576 posiciones, KV en FP8, 15 pool workers, lecturas directas PLE, ventana de especulación de 6.
- Latencia y throughput: no disponibles; el rendimiento de decodificación puede variar según el modo (mean85 tradea fidelidad por throughput potencial).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos base ni pesos de adaptador; es una receta de build y configuración, no un modelo listo para usar.
- Los modos mean85-rank3 y mean85-rank2 alteran el comportamiento del modelo mediante sustitución calibrada de expertos, lo que reduce la fidelidad respecto al modo full; no deben usarse sin evaluar el impacto en calidad.
- No se debe lanzar un fichero JSON de mean85 sin su entorno correspondiente: un flag de skip aislado puede llevar contribuciones a cero.
- La comprobación rápida del pack solo cubre cabecera y diseño; la verificación completa de integridad requiere el instalador del pack.
- El marcador de receta local selecciona el build pero no autentica un ejecutable de reemplazo; conviene comparar el fichero de checksums con una instantánea de confianza.
- La verificación de integridad del adaptador cd10 exige mantener los seis ficheros juntos y comprobar cada SHA-256.
- El contexto máximo configurado (1.048.576 posiciones) está sujeto a memoria disponible y carga de trabajo; puede no ser alcanzable en la práctica.
- El modo cd10 modifica el modelo aplicando un adaptador Loop v2; su uso sin el adaptador verificado invalida los tests de bucle.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales del modelo base; la licencia del repositorio es MIT, pero deben revisarse las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Repositorio experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Runtime
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente Basalt-Ada (revisión fijada): https://github.com/KurrynDev13/Basalt-Ada/tree/b9ea827aa27ef32e034833e67e9360d228631195
- Pack AdaMix 2.5: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt
- Pack AdaMix 2.23: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-2.23-Basalt
- Adaptador Loop v2, step 128: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Loop/tree/5e234edc344766c26495f7d7dce4173c83219d79
