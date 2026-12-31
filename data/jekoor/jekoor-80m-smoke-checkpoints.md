# Jekoor/jekoor-80m-smoke-checkpoints

## Resumen

Jekoor 80M smoke checkpoints es un artefacto de preentrenamiento publicado por Jekoor (Arya Septian Anggara, ingeniero de IA/ML en Indonesia) en formato safetensors con arquitectura Llama. Se trata de un checkpoint de prueba ("smoke artifact") orientado a validar el pipeline de entrenamiento de un futuro modelo mayor de 2.000 millones de parametros, que segun la propia model card aun no ha sido ejecutado.

El modelo declara el idioma indonesio (`id`) como unico soportado y lleva las etiquetas `jekoor`, `dataset` e `indonesian`, lo que sugiere un enfasis en corpus en indonesio. Por sus dimensiones (en el entorno de 80 millones de parametros, con metadatos del Hub que indican 1.130.816 parametros en los pesos y un repositorio de 0,1 GB) se situa en la categoria de modelos pequenos de investigacion, no en la de modelos listos para produccion.

Su relevancia ahora es limitada y de caracter tecnico: sirve como referencia de un pipeline de entrenamiento en curso y como ejemplo de publicacion de checkpoints intermedios en el Hub. No hay pipeline declarado, no hay descargas registradas en el momento de la consulta y no se aportan datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun la etiqueta `llama` del Hub) |
| Parametros totales | No disponible de forma consistente: el nombre del repositorio indica 80M; los metadatos del Hub registran 1.130.816 parametros en los pesos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Other (licencia personalizada, sin terminos detallados en la informacion disponible) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible es la etiqueta `llama` del Hub, que apunta a un transformer decoder-only de tipo Llama. No se especifican numero de capas, dimensiones ocultas, numero de cabezas de atencion, funcion de activacion ni vocabulario, mas alla de la referencia nominal a 80 millones de parametros en el nombre del repositorio.

En cuanto al entrenamiento, la model card indica explicitamente que se trata de un "smoke artifact/checkpoint; bukan final" y que el preentrenamiento completo de 2B "belum dijalankan" (no se ha ejecutado). No se detallan tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF, DPO o instruccion. Las etiquetas `jekoor`, `dataset` e `indonesian` indican un objetivo de datos en indonesio, pero sin cifras asociadas. No se documenta ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, hibridacion SSM, etc.).

## Capacidades

- Generacion de texto en indonesio: es la unica capacidad implicita por la declaracion de idioma y la arquitectura Llama.
- Razonamiento, codigo y matematicas: no disponible; no se documenta ni se evalua.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al indonesio segun la model card.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.
- Estado general: al ser un checkpoint de prueba, no hay garantia de coherencia ni de utilidad practica en tareas abiertas.

## Casos de uso

- Validacion de pipelines de entrenamiento: el checkpoint permite comprobar que el flujo de guardado en safetensors, carga en frameworks y trazabilidad en el Hub funciona antes de lanzar el preentrenamiento de 2B.
- Pruebas de integracion con frameworks de inferencia: sirve para verificar que el formato Llama exportado se carga correctamente en librerias como `transformers` o `llama.cpp` antes de disponer de los pesos finales.
- Experimentos de investigacion sobre modelos pequenos en indonesio: un modelo del orden de 80M puede usarse como base para estudios de scaling y ablaciones de tokenizacion con presupuesto de computo minimo.
- Smoke testing en CI: al caber en un repositorio de 0,1 GB, puede integrarse en pruebas automatizadas de pipelines de despliegue para detectar regresiones en la carga de pesos.
- Pruebas de cuantizacion y servido: permite ensayar flujos de cuantizacion (por ejemplo, a 4 u 8 bits) y de servido con vLLM o similares antes de escalar a modelos mayores.
- Reproduccion del estado del arte de entrenamiento: util como artefacto documental del progreso del proyecto Jekoor, sin uso directo en atencion al cliente, generacion de codigo en produccion ni tareas reales de negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al situarse en el entorno de 80M de parametros, la inferencia en fp32 requiere menos de 1 GB de VRAM; en fp16 o int8, del orden de cientos de MB. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) o incluso CPU; tambien A100/H100 si se integra en infraestructura compartida.
- Cabida en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 1 GB de VRAM libre; el modelo puede ejecutarse en CPU.
- Opciones de despliegue: `transformers`, `llama.cpp`, Ollama y vLLM son compatibles en principio con checkpoints de arquitectura Llama en safetensors, aunque no hay configuracion oficial publicada ni verificacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jekoor 80M smoke checkpoints | ~80M (segun nombre; metadatos del Hub: 1.130.816 en pesos) | No disponible | No publicado | Other | Hugging Face, 0 descargas, 1 like |
| Alternativas de la misma categoria (modelos pequenos en indonesio, tipo IndoBERT/IndoGPT) | Distintas segun modelo | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No evaluado en esta ficha |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa fiable con modelos comparables.

## Limitaciones y advertencias

- Es un artefacto de prueba ("smoke artifact/checkpoint"), no un modelo final; el preentrenamiento de 2B no se ha ejecutado segun la propia model card.
- Sus capacidades reales no han sido evaluadas ni documentadas: no hay benchmarks, ni ejemplos de uso, ni configuracion publicada.
- Sesgos conocidos: no disponibles; al no haberse documentado los datos de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: no evaluado; al ser un checkpoint intermedio no cabe esperar un comportamiento fiable en tareas abiertas.
- Restricciones de idioma: solo se declara indonesio; no hay evidencia de soporte de castellano u otros idiomas.
- Licencia: "other" con terminos no detallados; antes de cualquier uso comercial debe consultarse la licencia real del repositorio.
- Para produccion: no recomendado. El repositorio tiene 0,1 GB y 0 descargas en el momento de la consulta; la discrepancia entre el nombre (80M) y el metadato del Hub (1.130.816 parametros) sugiere que el artefacto puede no estar completo o que la contabilidad de parametros no es la esperada.

## Enlaces

- Hugging Face: https://huggingface.co/Jekoor/jekoor-80m-smoke-checkpoints
- Portfolio del autor: https://aryaseptian.my.id
- GitHub del autor: https://github.com/aryasep-a
- Hugging Face del autor: https://huggingface.co/aryasptn-a
