# ciruai/Mistral-5-Nano-DFlash2

## Resumen

Mistral-5-Nano-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa publicado por el usuario ciruai en Hugging Face, diseñado como complemento de Mistral 5 Nano (95B) y Mistral 5 Nano CVQ v4.0. No es un modelo de lenguaje autónomo: su función es proponer tokens candidatos que después verifica el modelo objetivo, de modo que la distribución de salida del modelo grande se preserva sin pérdidas mientras aumenta el rendimiento de decodificación.

El modelo se apoya en la arquitectura `DFlash2DraftModel` en bfloat16, con 5 capas (4 de atención deslizante con ventana de 4096 y 1 de atención completa), tamaño oculto de 3072, 24 cabezas de consulta y 8 de clave-valor, y un vocabulario de 262144 entradas. Los metadatos del Hub registran 921.720.064 parámetros y un repositorio de 1,8 GB, coherente con el fichero `model.safetensors` de 1.843.449.008 bytes.

Su relevancia es práctica: permite acelerar la inferencia de un modelo de 95B sin alterar su calidad, integrándose mediante el runtime Ciru RCS y el `mistral5-worker`, que descargan el borrador automáticamente junto al modelo objetivo. La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones adicionales respecto a una licencia permisiva estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer con 4 capas de atención deslizante y 1 de atención completa) |
| Parámetros totales | 921.720.064 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de atención deslizante de 4096; `num_target_layers=40` en el modelo objetivo) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | safetensors (`model.safetensors`, 1.843.449.008 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un borrador `DFlash2DraftModel` en bfloat16 de 5 capas: 4 capas con atención deslizante de ventana 4096 y 1 capa con atención completa. El tamaño oculto es de 3072 y el intermedio de 12288, con 24 cabezas de consulta y 8 de clave-valor de dimensión 128, y un vocabulario de 262144 entradas. El bloque de especulación es de tamaño 16.

El borrador se conecta al modelo objetivo mediante tomas de capas en los índices `[0, 10, 19, 29, 39]` sobre un total de `num_target_layers=40`, lo que indica que consume representaciones intermedias de Mistral 5 Nano para generar sus propuestas. Cada token propuesto se verifica contra `mistral-5-nano` o `mistral-5-nano-cvq`, preservando la distribución de salida del modelo objetivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sin pérdidas, verificados por el modelo objetivo.
- Aceleración de la fase de decodificación de Mistral 5 Nano (95B) y Mistral 5 Nano CVQ v4.0.
- Integración nativa con el runtime Ciru RCS a través de `mistral5-worker`, que descarga el borrador automáticamente junto al modelo objetivo.
- Compatibilidad con el vocabulario de 262144 tokens del modelo objetivo.
- No está pensado para uso independiente como modelo de texto; no se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión, audio ni multilingüismo.
- No se usa con los modelos Mistral 5 Flash.

## Casos de uso

- Servicio de inferencia de Mistral 5 Nano en producción: desplegar el borrador junto al modelo de 95B en el runtime `mistral5-worker` para aumentar los tokens por segundo en decodificación manteniendo la misma distribución de salida.
- Chat de baja latencia con contexto corto: los bloques de especulación de tamaño 16 y la ventana deslizante de 4096 encajan con respuestas multi-turno donde la latencia percibida es crítica.
- Despliegue de Mistral 5 Nano CVQ v4.0: el mismo borrador sirve para la variante CVQ del modelo objetivo, evitando gestionar artefactos distintos por variante.
- Ajuste de infraestructura en inferencia gestionada: usar el borrador como palanca de rendimiento sin cambiar de modelo ni de cuantización del objetivo.
- Validación de pipelines de evaluación: comparar los resultados del modelo objetivo con y sin decodificación especulativa para confirmar que no hay divergencias en la distribución de salida.
- Integración con Ciru RCS en entornos con orquestación propia: al descargarse automáticamente el borrador, se reduce la configuración manual en despliegues con réplicas del modelo de 95B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El borrador en bfloat16 ocupa aproximadamente 1,8 GB en mémoria (pesos de 1.843.449.008 bytes), más los costes de activaciones y del bloque de especulación.
- El borrador no funciona solo: requiere cargar en paralelo Mistral 5 Nano (95B) o Mistral 5 Nano CVQ v4.0, que dominan el presupuesto de VRAM.
- GPU recomendadas: no disponible. El requisito real viene marcado por el modelo objetivo de 95B, no por el borrador.
- No cabe en GPU de consumo por sí solo si se considera el modelo objetivo; el borrador en sí es pequeño y apto para cualquier GPU con al menos unos pocos GB libres.
- Opciones de despliegue: Ciru RCS con el runtime nativo `mistral5-worker`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se ofrecen en la información proporcionada modelos borrador comparables de otros proveedores ni resultados medidos frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: genera borradores que deben ser verificados por Mistral 5 Nano o Mistral 5 Nano CVQ v4.0.
- No se usa con Mistral 5 Flash; la integración está limitada a los modelos indicados.
- Licencia con condiciones adicionales (Mistral 5 Ecosystem Open-Weight License), no una licencia permisiva estándar: revisar `LICENSE.md` antes de un uso comercial.
- Idiomas soportados no disponibles, lo que impide garantizar el comportamiento multilingüe sin pruebas propias.
- No hay benchmarks publicados que midan el factor de aceleración real ni la tasa de aceptación del borrador.
- El repositorio no registra descargas ni "likes", por lo que no hay evidencia de uso en producción por parte de la comunidad.
- Arquitectura, parámetros y riesgos de alucinación están sujetos a los del modelo objetivo; el borrador, por diseño, no altera la distribución de salida si la verificación se aplica correctamente.

## Enlaces

- [Hugging Face: ciruai/Mistral-5-Nano-DFlash2](https://huggingface.co/ciruai/Mistral-5-Nano-DFlash2)
- [Ciru RCS para Mistral 5](https://rcs.ciru.ai/mistral-5)
- Modelo base: `mistralai/Mistral-5-Nano` (referenciado en la model card; no se proporciona URL directa en la información disponible)
