# gal-run/gal-sweeper

## Resumen

GAL Sweeper es un experimento de búsqueda de arquitecturas (architecture search) documentado por el usuario gal-run, basado en el protocolo `autoresearch` de Andrej Karpathy y adaptado para ejecutarse en una GPU RTX 2060 con 6 GB de VRAM. El proyecto no es un modelo entrenado listo para usar, sino un registro de investigación que describe el bucle de búsqueda automática seguido por un agente para identificar configuraciones de entrenamiento prometedoras para un modelo de codificación denominado Swift.

El repositorio contiene únicamente documentación del setup de entrenamiento: un whitepaper de tres páginas y la descripción del bucle de experimentación. La model card indica explícitamente que no incluye pesos del modelo, código ejecutable de entrenamiento ni resultados de benchmarks. Las etiquetas del repositorio lo clasifican como `architecture-search`, `autonomous-research` y `nanoGPT`, con licencia Apache 2.0.

Su relevancia radica en documentar una metodología de búsqueda autónoma de hiperparámetros y arquitecturas en hardware de consumo, con métricas objetivas (`val_bpb`) y un protocolo reproducible, aunque los resultados de transferencia a modelos mayores quedan como cuestión abierta según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo nanoGPT (configuración escalada: `n_layer` 6, `n_embd` 192) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (`MAX_SEQ_LEN` en la configuración de la RTX 2060) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El proyecto se basa en el protocolo `autoresearch` de Karpathy, en el que un agente opera sobre una única rama y optimiza una única métrica (`val_bpb`). El agente propone un cambio en `train.py`, ejecuta un experimento de 5 minutos, conserva el cambio si `val_bpb` mejora y lo revierte en caso contrario. El archivo `prepare.py` permanece congelado y define el data loader, el tokenizador, el presupuesto de 5 minutos y la función `evaluate_bpb`.

La adaptación al hardware disponible (RTX 2060, 6 GB) reduce los valores respecto a la configuración de referencia en H100: `DEVICE_BATCH_SIZE` pasa de 128 a 4, `MAX_SEQ_LEN` de 2048 a 512, `n_embd` de 768 a 192 y `n_layer` de 12 a 6. El pico de FLOPS en BF16 se fija en 4.5e12 medidos en lugar de los 989.5e12 del H100. Como la GPU es Turing (cc 7.5) y FlashAttention-3 requiere Hopper (cc 9.0), la ruta de atención utilizada es `F.scaled_dot_product_attention`. No se documentan datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- El repositorio no publica un modelo entrenado con pesos utilizables, por lo que no se pueden verificar capacidades de inferencia.
- El proyecto documenta una metodología de búsqueda autónoma de arquitecturas e hiperparámetros.
- El bucle de experimentación está orientado a la optimización de una métrica de validación (`val_bpb`) bajo un presupuesto fijo de 5 minutos por experimento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo en el modelo resultante.
- No se menciona ningún modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de búsqueda de arquitecturas en GPU de consumo: el repositorio documenta los valores concretos de configuración para una RTX 2060 de 6 GB, lo que permite replicar el setup en hardware similar.
- Estudio de metodologías de investigación autónoma: sirve como referencia para diseñar bucles agente-métrica con presupuesto fijo y control de versiones por rama.
- Comparación de estrategias de escalado: los valores de `DEVICE_BATCH_SIZE`, `MAX_SEQ_LEN`, `n_embd` y `n_layer` frente a la configuración H100 permiten analizar cómo se degrada el setup al reducir memoria.
- Documentación de fallbacks de atención: el uso de `F.scaled_dot_product_attention` en lugar de FlashAttention-3 en arquitecturas Turing es un caso práctico de compatibilidad.
- Base para transferencia de recetas: el autor plantea si las recetas encontradas en modelos pequeños transfieren a modelos mayores, lo que convierte el repositorio en punto de partida para validar esa hipótesis.
- Referencia de licencia y trazabilidad: al estar bajo Apache 2.0 y documentar el protocolo, puede citarse como antecedente metodológico en trabajos de búsqueda de arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el repositorio no contiene resultados de benchmarks ni pesos del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados).
- GPU de referencia para el entrenamiento documentado: RTX 2060 con 6 GB de VRAM.
- Configuración de entrenamiento adaptada: `DEVICE_BATCH_SIZE` 4, `MAX_SEQ_LEN` 512, `n_embd` 192, `n_layer` 6.
- GPU de referencia del protocolo original: H100 (con `DEVICE_BATCH_SIZE` 128, `MAX_SEQ_LEN` 2048, `n_embd` 768, `n_layer` 12 y pico BF16 de 989.5e12 FLOPS).
- Compatibilidad de atención: FlashAttention-3 no es aplicable en Turing (cc 7.5); se usa `F.scaled_dot_product_attention`.
- Opciones de despliegue: no disponible (no hay artefactos de inferencia publicados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| GAL Sweeper | no disponible | 512 (configuración RTX 2060) | Apache 2.0 | No (solo documentación) |
| nanoGPT (Karpathy) | Configurable | Configurable | MIT (según repositorio original) | Código disponible, sin pesos preentrenados |
| autoresearch (Karpathy) | no aplica (protocolo) | no aplica | Según repositorio original | Protocolo y código |

No se dispone de datos de rendimiento comparativo porque el repositorio no publica benchmarks ni pesos.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, código ejecutable de entrenamiento ni resultados de benchmarks; es únicamente documentación del setup.
- Los resultados de transferencia de las recetas encontradas a modelos de mayor tamaño no están verificados y el autor lo señala como cuestión abierta.
- Las constantes de hardware descritas corresponden a una única configuración de GPU (RTX 2060, 6 GB); no hay garantía de que los valores escalen a otras tarjetas.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque no existe un modelo entrenado evaluable.
- La licencia Apache 2.0 permite uso comercial del contenido del repositorio, pero al no haber pesos ni artefactos de inferencia, no hay restricciones prácticas de uso de modelo que analizar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gal-run/gal-sweeper
- Whitepaper "16 · What did the small search actually select?": https://huggingface.co/gal-run/gal-sweeper/resolve/main/whitepapers/16-sweeper.pdf
- Protocolo `autoresearch` de Andrej Karpathy: https://github.com/karpathy/autoresearch
