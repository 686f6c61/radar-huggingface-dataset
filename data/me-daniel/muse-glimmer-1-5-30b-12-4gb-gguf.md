# Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de Meta (identificador base `meta-models/Muse-Glimmer-1.5-30B`) orientado a programación y trabajo con agentes: escritura y corrección de código, llamada a herramientas y razonamiento paso a paso. Acepta texto, imágenes y vídeo y responde en texto. El repositorio reseñado es una recuantización no oficial a formato GGUF publicada por el usuario Me-Daniel, con 31.684 descargas y 3 "likes", creada el 19 de diciembre de 2026 y actualizada el 27 de diciembre de 2026.

La aportación de este repositorio no es el modelo en sí, sino el empaquetado para equipos con poca memoria: distribuye variantes de 8,4 GB (`IQ2_XXS`), 9,1 GB (`IQ2_S`), 9,8 GB (`IQ2_M`, versión antigua) y 12,4 GB (`IQ3_M`), pensadas respectivamente para tarjetas de 10 GB, Macs de 16 GB o GPUs de 12 GB, y Macs de 24 GB o GPUs de 16 GB. La técnica propietaria "DMix" mezcla los tensores según la deriva medida frente a la versión de 8 bits y se afina sobre las respuestas de esa misma versión.

Es relevante ahora porque demuestra que un modelo de casi 28.000 millones de parámetros con capacidad de visión puede ejecutarse con llama.cpp en hardware de consumo, con una deriva declarada de 0,025 frente a la versión de 8 bits en el archivo de 12,4 GB y resultados de tareas muy cercanos a la versión oficial de 4 bits de Meta, que ocupa 3,3 GB más. El contexto operativo recomendado en la documentación es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base se describe como multimodal de 30B con lector de imagenes de 1,7 GB; no se detalla si es denso o MoE) |
| Parametros totales | 27.854.794.240 (metadatos del Hub, etiquetado comercialmente como 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue; 8.192 en el comando especifico para tarjetas de 10 GB (`--fit-ctx 8192`) |
| Tipos de cuantizacion | GGUF: `IQ2_XXS` (8,4 GB, ~10,0 GB de descarga), `IQ2_S` (9,1 GB, ~10,7 GB), `IQ2_M` (9,8 GB, version antigua), `IQ3_M` (12,4 GB, ~14,1 GB). Mezcla propietaria DMix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp, con el lector de imagenes de Meta (1,7 GB) incluido en la descarga |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base: la model card del repositorio GGUF no detalla numero de capas, tipo de atencion, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO. Lo unico que se afirma es que el archivo de 9,1 GB se organiza en 52 capas y que las capas con pesos feed-forward mas grandes se concentran ligeramente pasada la mitad de la red, segun la visualizacion incluida en el README.

El entrenamiento relevante aqui es el proceso de cuantizacion. La variante "DMix, tuned" mezcla los tensores de las variantes de 8,4 y 9,1 GB segun la deriva medida contra la version de 8 bits y despues ajusta los valores de escalado internos de los pesos comprimidos para acercarse a esa referencia, sin cambiar tamano ni consumo de memoria. La version de 9,1 GB de diciembre de 2026 reduce la deriva un 31 % frente a la anterior del mismo tamano (0,112 a 0,077) sobre 48 prompts de prueba ajenos al entrenamiento. La de 8,4 GB presenta una deriva de 0,139 frente a 0,167 de OM-IQ2_XXS (un 16 % menor). En la comparativa de 72 prompts, la de 12,4 GB obtiene 0,025 frente a 0,029 de UD-Q2_K_XL y 0,030 de UD-IQ2_M.

## Capacidades

- Generacion de texto con modo de razonamiento configurable (`--reasoning-effort`, con niveles `low` y `xhigh`; Meta recomienda `high` para tareas de codigo, agentes y problemas dificiles).
- Entrada multimodal: texto, imagenes y video; la salida es siempre texto.
- Escritura y correccion de codigo.
- Llamada a herramientas (tool calling), evaluada explicitamente en las pruebas del autor.
- Razonamiento matematico.
- Seguimiento de instrucciones.
- Flujos de agente con razonamiento en varios pasos.
- Decodificacion especulativa opcional con el modelo auxiliar DFlash-2 de Meta (1,9 GB), que acelera la generacion entre 1,4 y 1,7 veces sin alterar la calidad segun el autor.
- Compatibilidad con `llama-server` y clientes basados en llama.cpp (LM Studio, entre otros), con recorte de memoria para texto (`--no-mmproj`) y para tarjetas de 12 GB (`--no-mmproj-offload`).

## Casos de uso

- Asistente de codigo en portatiles con GPU de 10-12 GB: las variantes `IQ2_XXS` e `IQ2_S` encajan en esas tarjetas y permiten generar y corregir codigo en local sin depender de la nube, usando el modo `low` para respuestas rapidas y `xhigh` para depurar errores complejos.
- Agente de automatizacion de tareas con tool calling: el modelo esta entrenado para invocar herramientas; instalado con `llama-server` puede conectarse a un orquestador que exponga funciones via API compatible con endpoints, y las pruebas del autor muestran que la cuantizacion IQ3_M conserva un 84,5 % de acierto en tareas de tool calls frente al 83,3 % de la version de 4 bits de Meta.
- Analisis de documentacion tecnica con imagenes: capturas de pantalla de errores, diagramas de arquitectura o tablas escaneadas pueden pasar al modelo como entrada junto con la pregunta de texto, manteniendo el lector de imagenes cargado en memoria.
- Revision de codigo en un flujo de integracion continua: el modelo puede desplegarse como servicio HTTP y recibir diffs o fragmentos de codigo para senalar problemas de estilo o logica, con el contexto de 32K tokens suficiente para archivos de codigo grandes.
- Tutor de matematicas y problemas paso a paso: el modo de razonamiento extensivo (`xhigh`) permite generar cadenas de razonamiento detalladas en local, util en entornos educativos con requisitos de privacidad.
- Prototipado en un Mac de 16 GB: la variante `IQ2_S` permite investigar un modelo de esta escala sin hardware dedicado, usando Metal de Apple; con el modelo auxiliar DFlash-2 se alcanzan 24,3 tokens por segundo frente a 15,5 sin el.
- Generacion de respuestas sobre video corto para catalogacion: el modelo acepta video como entrada y puede describir o clasificar contenido en un flujo de indexado interno, siempre que el presupuesto de memoria lo permita (se necesita al menos 32 GB en Mac o 24 GB en GPU para cargar la vision junto con el modelo grande).

## Benchmarks y rendimiento

Las cifras disponibles proceden de las mediciones del autor del repositorio sobre derivas de cuantizacion y porcentaje de tareas resueltas, no de benchmarks estandar de la comunidad. No hay datos de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

| Metrica | Valor | Referencia |
|---|---|---|
| Deriva frente a version de 8 bits (72 prompts), IQ3_M | 0,025 | UD-Q2_K_XL 0,029; UD-IQ2_M 0,030; KLDQ-v4 IQ3_S 0,042; IQ3_S (AtomicChat) 0,051; IQ3_XS 0,065 |
| Deriva frente a version de 8 bits (48 prompts), IQ2_S (dic-2026) | 0,077 | Version anterior del mismo tamano: 0,112 |
| Deriva frente a version de 8 bits (48 prompts), IQ2_XXS | 0,139 | OM-IQ2_XXS: 0,167 |
| Seguimiento de instrucciones, IQ3_M | 88,5 % | Version de 4 bits de Meta: 87,4 % |
| Codigo, IQ3_M | 79,6 % | Version de 4 bits de Meta: 79,1 % |
| Tool calls, IQ3_M | 84,5 % | Version de 4 bits de Meta: 83,3 % |
| Velocidad en Mac M5 Pro, IQ3_M | 24,2 tokens/s con DFlash-2 | 14,4 tokens/s sin DFlash-2 |
| Velocidad en Mac M5 Pro, IQ2_S | 24,3 tokens/s con DFlash-2 | 15,5 tokens/s sin DFlash-2 |
| Velocidad en Mac M5 Pro, IQ2_XXS | 22,6 tokens/s con DFlash-2 | 16,5 tokens/s sin DFlash-2 |

El propio autor advierte que las diferencias de puntuacion inferiores a un punto porcentual pueden ser casualidad. Las pruebas de tareas para las variantes IQ2_S e IQ2_XXS no mostraron perdida clara frente a versiones anteriores del mismo tamano.

## Requisitos de hardware

- GPU de 10 GB: `IQ2_XXS` (10,0 GB de descarga). Es un ajuste tenso; hay que cerrar otras aplicaciones y ejecutar con `--fit-target 384 --fit-ctx 8192 --no-mmproj-offload`; si falta memoria, subir 384 a 768.
- GPU de 12 GB o Mac de 16 GB: `IQ2_S` (10,7 GB de descarga). En GPU de 12 GB, para imagenes se recomienda `--no-mmproj-offload`.
- GPU de 16 GB o mas, Mac de 24 GB o mas: `IQ3_M` (14,1 GB de descarga).
- Para solo texto y menos memoria: anadir `--no-mmproj`, que evita cargar el lector de imagenes de 1,7 GB.
- Modelo auxiliar DFlash-2 (1,9 GB): no usarlo en Mac de 16 GB ni en tarjetas de 10 y 12 GB; en Mac de 24 GB y GPU de 16 GB solo cabe con `--no-mmproj`; con 32 GB en Mac o 24 GB en GPU cabe tambien con imagenes.
- Opciones de despliegue: llama.cpp compilado a partir del 18 de diciembre de 2026 (probado con el build b4db4eb), `llama-server`, LM Studio u otras aplicaciones basadas en llama.cpp, con servidor web en `http://localhost:9931`.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 64 --min-p 0`, `-ngl 99`, `-np 1`.
- Rendimiento medido en Mac M5 Pro: entre 14,4 y 16,5 tokens por segundo sin el modelo auxiliar y entre 22,6 y 24,3 con el, segun la variante.
- No se proporcionan estimaciones de VRAM para GPU discretas ni cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos de modelos directamente comparables en la informacion proporcionada. Las unicas referencias son otros archivos GGUF del mismo modelo base, medidos por el autor:

| Archivo | Tamano | Deriva (72 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B IQ3_M (este repo) | 12,4 GB | 0,025 | Apache 2.0 | Hugging Face, Me-Daniel |
| UD-Q2_K_XL | ~12,4 GB | 0,029 | No disponible | No disponible |
| UD-IQ2_M | ~12,4 GB | 0,030 | No disponible | No disponible |
| KLDQ-v4 IQ3_S | ~12,4 GB | 0,042 | No disponible | No disponible |
| IQ3_S (AtomicChat) | ~12,4 GB | 0,051 | No disponible | No disponible |
| IQ3_XS | ~12,4 GB | 0,065 | No disponible | No disponible |
| OM-IQ2_XXS | ~8,4 GB | 0,167 (48 prompts) | No disponible | No disponible |
| Version de 4 bits de Meta (modelo base) | ~15,7 GB | No disponible | Apache 2.0 | repo `meta-models/Muse-Glimmer-1.5-30B-GGUF` |

## Limitaciones y advertencias

- El repositorio es una cuantizacion no oficial de terceros; el mantenimiento y la reproducibilidad dependen del autor Me-Daniel, no de Meta.
- Los archivos IQ2 e IQ3 introducen perdida de calidad medible: la version de 8,4 GB deriva aproximadamente 1,4 veces mas que la de 9,1 GB, y la de 9,1 GB aun presenta una deriva de 0,077 frente a la referencia de 8 bits.
- La model card contiene una errata en el comando de ejemplo (almacena `Me-Daniel/Muse-Glimmer-1.5-30B-GGUF` mientras que el identificador real incluye `-12.4GB-`); hay que comprobar el identificador antes de copiar los comandos.
- El autor indica que las variantes de 8,4 y 9,1 GB se actualizaron el 26 de diciembre de 2026: quien las descargase antes debe volver a descargarlas para obtener las cifras declaradas.
- La variante IQ2_XXS es un ajuste muy tenso en tarjetas de 10 GB y el contexto puede quedar limitado a 8.192 tokens.
- El uso con imagenes exige reservar 1,7 GB adicionales para el lector; en GPU de 12 GB obliga a desplazar ese componente a memoria del sistema, con mayor latencia.
- Los datos de benchmarks son mediciones internas del autor sobre su propio conjunto de prompts; no se han publicado resultados en MMLU, HumanEval ni GSM8K en la informacion disponible.
- No se especifican los idiomas soportados, por lo que no puede afirmarse el rendimiento en castellano ni en otros idiomas.
- Aunque la licencia declarada es Apache 2.0, no se detallan restricciones adicionales de la licencia del modelo base; conviene revisar la model card del repositorio original.
- Riesgo de alucinacion y sesgos conocidos: no se han documentado en la informacion disponible, aunque son esperables en un modelo de lenguaje de esta categoria.
- El modelo auxiliar de decodificacion especulativa no cabe en configuraciones con 16 GB en Mac o tarjetas de 10 y 12 GB sin renunciar a la vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF de Meta y modelo auxiliar DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Descargas de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
