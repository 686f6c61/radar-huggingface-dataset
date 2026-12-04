# aakaashj/Qwen4-35B-A3B-TFQ-Ultra

## Resumen

Qwen4-35B-A3B-TFQ-Ultra es un checkpoint experimental publicado por el usuario aakaashj en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de una conversión de formato y cuantización realizada con la herramienta TFQ 4.2.0 (TensorFold Quantization) y un adaptador de layout de expertos específico para Qwen4 en BF16. Su propósito declarado es servir como vista previa de formato (47,07 GB) para probar la compatibilidad con el runtime TensorFold.

La relevancia de esta ficha es limitada y fundamentalmente técnica: el propio autor advierte de que el checkpoint no carga en las builds de TensorFold probadas. TensorFold 1.3.8 rechaza el backend `qwen4_moe`, y el código fuente en el commit `78d4b02110ab` reconoce el tipo de modelo pero rechaza su layout tensorial de 2.048 de ancho porque el cargador CUDA espera el layout Flash Next de 2.560 de ancho. La generación extremo a extremo y el offloading a SSD sobre Metal quedan sin verificar.

El modelo base es un MoE de Qwen con 40 capas de expertos enrutados; la conversión cuantiza esas capas a 4,5 bits por peso, mientras que el codificador de visión, los pesos MTP y otros tensores conservan su precisión original. El repo incluye además ocho ficheros FP8 de n-gramas (20,48 GB) con las 128 partes de tabla, pensados para lookup respaldado por SSD. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tipo `qwen4_moe`), derivado de Qwen4-35B-A3B; 40 capas de expertos enrutados |
| Parametros totales | 24.611.007.124 (segun safetensors del repo); el nombre comercial indica 35B-A3B, discrepancia no aclarada en la model card |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Ultra a 4,5 bits por peso en las 40 capas de expertos; vision encoder, MTP y otros tensores en precision de origen (BF16); n-gramas en FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards TFP5 de expertos) + 8 ficheros FP8 de n-gramas; formato propietario TensorFold |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento nuevo: es una conversión del Qwen4-35B-A3B en BF16 (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) mediante TFQ 4.2.0 (commit `4acdaa3a31450e6df10d6bf7dcb519b380fb99b4`) con un adaptador de layout de expertos para Qwen4. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) con 40 capas de expertos enrutados, y el modelo base incorpora además un codificador de visión y pesos MTP (multi-token prediction), que en esta conversión se mantienen en su precision original.

La innovación técnica del artefacto no está en el modelo sino en el pipeline de cuantización: TFQ Ultra aplica 4,5 bits por peso a los expertos enrutados y el paquete añade ocho ficheros FP8 de n-gramas con 128 partes de tabla (20,48 GB) diseñados para lookup respaldado por SSD. La verificación reportada incluye checksum correcto en los 40 shards TFP5 de expertos, validación de cabeceras y tamaños en las 128 partes de n-gramas, y una prueba separada en Spark 1 sobre 4.096 filas de n-gramas muestreadas que confirmó lecturas posicionales en SSD y coincidencia byte a byte entre CUDA y el decodificador de referencia en CPU.

## Capacidades

- No hay información verificada sobre capacidades funcionales de este checkpoint: el autor declara que la generación extremo a extremo no está verificada.
- El modelo base Qwen4-35B-A3B es un MoE con codificador de visión y pesos MTP, por lo que se le presuponen capacidades multimodales y de predicción multi-token, aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Evaluación de compatibilidad de runtimes: el caso de uso declarado por el autor es probar si TensorFold y sus cargadores CUDA/Metal aceptan el layout de 2.048 de ancho de este checkpoint; sirve como banco de pruebas para desarrolladores del propio runtime.
- Validación de pipelines de cuantización: equipos que trabajen en TFQ pueden usar el artefacto para comprobar que el adaptador de layout de expertos de Qwen4 produce shards con checksums correctos y cabeceras válidas.
- Pruebas de lookup en SSD de n-gramas: los ocho ficheros FP8 con 128 partes permiten experimentar con lectura posicional en SSD y comparar la salida del decodificador CUDA con la referencia en CPU, como ya se hizo en la prueba Spark 1.
- Investigación sobre representación de expertos en 4,5 bits: útil para estudiar el impacto del ancho de tensor y del layout en la fidelidad de la decodificación, no para producción.
- Reproducción de incidencias del cargador: sirve como caso de regresión para el error de rechazo del backend `qwen4_moe` y del layout de 2.048 frente al de 2.560 de Flash Next.
- Archivado de formato: como vista previa de formato, permite conservar una referencia del estado de TFQ Ultra 4,5 bits sobre Qwen4 para comparaciones futuras cuando el runtime madure.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de integridad (checksums de los 40 shards TFP5, cabeceras y tamaños de las 128 partes de n-gramas, y coincidencia byte a byte CUDA/CPU en 4.096 filas muestreadas), no métricas de calidad o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repo ocupa 47,0 GB en total, de los cuales 20,48 GB son n-gramas FP8 pensados para SSD, por lo que la huella en VRAM dependería del runtime y del offloading.
- GPU recomendadas: no disponible; el autor menciona pruebas en CUDA y en Metal (SSD offloading sin verificar).
- ¿Cabe en GPU de consumo? No confirmado; con 24,6B parámetros declarados en safetensors y cuantización de 4,5 bits en expertos, el peso de los expertos podría situarse en el rango de 13-14 GB, pero el total del repo y los tensores en BF16 impiden afirmarlo sin pruebas.
- Opciones de despliegue: únicamente TensorFold (versiones 1.3.8 y el código en `78d4b02110ab`), ambas con fallo de carga documentado; no hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generación extremo a extremo no está verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Ultra | 24,6B (safetensors) / 35B-A3B nominal | no disponible | Apache 2.0 | Experimental, no carga en TensorFold probado | Cuantizado a 4,5 bits en expertos, incluye n-gramas FP8 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | Apache 2.0 | Disponible | Modelo original en BF16 del que deriva este checkpoint |
| Otras conversiones TFQ de Qwen4 | no disponible | no disponible | Apache 2.0 | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- El checkpoint falla al cargar en las builds de TensorFold probadas: la versión 1.3.8 rechaza el backend `qwen4_moe` y el código en `78d4b02110ab` rechaza el layout de 2.048 de ancho frente al esperado de 2.560 de Flash Next.
- La generación extremo a extremo y el offloading a SSD sobre Metal están sin verificar, según el propio autor.
- Discrepancia entre el nombre (35B-A3B) y los parámetros reales en safetensors (24.611.007.124); no se aclara en la model card.
- Es un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados para este checkpoint; al ser una conversión de cuantización, hereda los del modelo base, pero no hay mediciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato propietario de TensorFold y la falta de soporte en runtimes estándar limitan su viabilidad práctica.
- El lookup de n-gramas requiere soporte de runtime para cargar bajo demanda en una sesión TensorFold completa de Qwen4, que aún no existe.
- No apto para despliegue en producción en su estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakaashj/Qwen4-35B-A3B-TFQ-Ultra
- Modelo base Qwen4-35B-A3B (commit referenciado): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Herramienta TFQ (commit 4.2.0): https://github.com/ashhart/TFQ/tree/4acdaa3a31450e6df10d6bf7dcb519b380fb99b4
