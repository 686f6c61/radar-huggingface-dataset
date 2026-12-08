# Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake

## Resumen

Este repositorio contiene una cuantización FITQ de 6,00 bits por peso (bpw) del modelo borrador (drafter) RadixArk/Qwen4-35B-A3B-Dflash2, publicada por Morrowmake. No es un modelo de lenguaje autónomo: se trata de un cabezal de decodificación especulativa diseñado para ejecutarse junto al checkpoint objetivo Qwen4-35B-A3B dentro del motor TensorFold. El drafter propone bloques de tokens que el modelo objetivo verifica, de modo que la salida final es idéntica a la del objetivo y solo se acelera la generación.

El modelo original es un DFlash2DraftModel de 395,2 millones de parámetros con cinco capas causales GQA, tamaño oculto de 2.048, 16 cabezales de consulta y 2 de clave/valor, y una ventana deslizante de 2.048 tokens. La cuantización reduce el peso de 790,3 MB en BF16 a 455,7 MB en un único fichero `.fitq`, manteniendo exactos los tensores de normas, sesgos y pesos del selector.

Su relevancia es práctica: permite incorporar decodificación especulativa con un coste de memoria y almacenamiento notablemente menor en despliegues de Qwen4-35B-A3B sobre TensorFold, sin alterar las salidas del modelo objetivo. Está pensado para entornos donde el ancho de banda de memoria y el espacio en disco son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas causales GQA, ventana deslizante de 2.048 tokens) |
| Parametros totales | 395,2 M |
| Parametros activos | no disponible |
| Longitud de contexto | ventana deslizante de 2.048 tokens |
| Tipos de cuantizacion | FITQ 6,00 bpw (`t6`) en las 47 capas lineales; 34 tensores exactos (normas 1D, sesgos y pesos del selector) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (fichero unico `.fitq`, 455.691.776 bytes, 128 tensores) |

## Arquitectura y entrenamiento

El drafter es un transformer con cinco capas causales de atención GQA: tamaño oculto de 2.048, 16 cabezales de consulta, 2 cabezales de clave/valor y ventana deslizante de 2.048 tokens. Comparte con el checkpoint objetivo Qwen4-35B-A3B el embedding, el `lm_head`, el tokenizador y la plantilla de chat, por lo que no necesita vocabulario propio.

El mecanismo de borrador utiliza un ancho de verificación de 8 tokens (1 ancla más 7 propuestas) y un selector top-16 de rango 256, con tomas auxiliares de las capas 19, 23, 27, 31 y 35 del modelo objetivo. La cuantización FITQ aplica 6,00 bpw a las 47 capas lineales y conserva exactamente los tensores sensibles. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Decodificación especulativa: propone bloques de hasta 8 tokens que el modelo objetivo verifica, preservando las salidas del objetivo.
- Integración con TensorFold mediante el flag `--drafter`, cargando el drafter junto al checkpoint objetivo.
- Compatibilidad verificada con los checkpoints FITQ de Qwen4-35B-A3B de 5,00 bpw y 3,20 bpw de Morrowmake, y con futuros tamaños FITQ del mismo modelo.
- Comprobación automática de emparejamiento mediante `model_type=qwen4_moe` y `config_sha256=14f1a7430d1af641` (verificado PASS).
- No genera texto de forma autónoma; carece de capacidades propias de razonamiento, código, matemáticas, visión o tool calling.
- No se ha documentado soporte multilingüe específico en la información disponible.

## Casos de uso

- Aceleración de inferencia en producción: se carga como `--drafter` junto a Qwen4-35B-A3B en TensorFold para reducir la latencia de generación manteniendo las salidas del objetivo.
- Despliegue con memoria limitada: sus 455,7 MB en FITQ 6,00 bpw permiten añadir decodificación especulativa en GPUs donde un drafter en BF16 (790,3 MB) resultaría ajustado.
- Servicios de chat multi-turno: la ventana deslizante de 2.048 tokens y el ancho de verificación de 8 encajan en flujos conversacionales donde prima la latencia por token.
- Pipelines de generación por lotes: el menor tamaño del drafter reduce la presión sobre el ancho de banda de memoria en despliegues con múltiples instancias.
- Distribución de artefactos: al ser un único fichero `.fitq` con SHA-256 publicado, facilita la verificación de integridad en entornos de CI/CD.
- Experimentación con decodificación especulativa: sirve para comparar configuraciones de cuantización del drafter (6,00 bpw frente a BF16) sobre el mismo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 456 MB para los pesos en FITQ 6,00 bpw, más memoria para activaciones y caché KV de la ventana de 2.048 tokens.
- Requiere además cargar el checkpoint objetivo Qwen4-35B-A3B (en FITQ 5,00 bpw o 3,20 bpw), cuyo consumo de memoria domina el despliegue.
- GPU recomendadas: no disponible de forma específica; el drafter es lo suficientemente pequeño para caber en GPUs de consumo, pero el objetivo de 35B condiciona el hardware global.
- Opciones de despliegue: motor TensorFold con el flag `--drafter`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake | 395,2 M | 2.048 (ventana) | FITQ 6,00 bpw | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (upstream) | 395,2 M | 2.048 (ventana) | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake (objetivo compatible) | no disponible | no disponible | FITQ 5,00 bpw | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake (objetivo compatible) | no disponible | no disponible | FITQ 3,20 bpw | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como drafter junto a un checkpoint objetivo compatible en TensorFold.
- La compatibilidad está restringida a objetivos Qwen4-35B-A3B con `model_type=qwen4_moe` y `config_sha256=14f1a7430d1af641`; otros checkpoints pueden no emparejar.
- La cuantización a 6,00 bpw puede afectar la tasa de aceptación de las propuestas, aunque la verificación contra el objetivo preserva la salida final.
- La ventana deslizante de 2.048 tokens limita el contexto útil del drafter.
- No se documentan sesgos, riesgos de alucinación específicos ni comportamiento multilingüe en la información disponible; al heredar el objetivo, sus sesgos son los del modelo Qwen4-35B-A3B.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.
- El repositorio tiene 0,5 GB y 234 descargas; conviene verificar el SHA-256 antes de su uso en producción.

## Enlaces

- [Hugging Face: Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake)
- [Modelo base: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Modelo objetivo: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Objetivo compatible: Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake)
- [Objetivo compatible: Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake)
- [Repositorio FITQ](https://github.com/Morrowmake/fitq)
- [Repositorio TensorFold](https://github.com/ashhart/TensorFold)
