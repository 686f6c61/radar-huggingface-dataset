# miosecreto/mioesmio

## Resumen
mioesmio, publicado por el usuario miosecreto, es una derivación fusionada de forma permanente de un checkpoint fuente bajo la marca RedCraft H3. El repositorio ocupa 21,0 GB y conserva exactamente la cuantización del checkpoint original: cuantización tensorwise en int8 con grupos de 256 para 200 proyecciones y almacenamiento en BF16 para 8 proyecciones del refinador de tokens.

No se trata de un modelo nuevo entrenado desde cero, sino de una fusión derivada que mantiene los pesos cuantizados del origen y no modifica los ficheros fuente. El repositorio está marcado como privado en la model card y su licencia indicada es "other", por lo que las condiciones reales de uso dependen de los términos del modelo y de los adaptadores originales, que la model card obliga a revisar antes de cambiar la visibilidad o redistribuir los ficheros.

Su relevancia es limitada y muy específica: interesa como punto de descarga de un artefacto ya fusionado con un esquema de cuantización concreto, no como modelo documentado para evaluación. La información pública disponible es mínima y muchos parámetros técnicos no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo menciona proyecciones y un refinador de tokens) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 tensorwise con grupos de 256 en 200 proyecciones; BF16 en 8 proyecciones del refinador de tokens |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 21,0 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura subyacente. La única información técnica explícita es el esquema de cuantización heredado del checkpoint fuente: cuantización tensorwise en int8 con tamaño de grupo 256 aplicada a 200 proyecciones, y 8 proyecciones del refinador de tokens mantenidas en BF16. El nombre "ConvRot" aparece asociado a ese esquema de cuantización, pero no se documenta su implementación.

No hay datos sobre tokens de entrenamiento, composición del dataset, fases de alineamiento (RLHF, DPO u otras) ni innovaciones técnicas. El proceso aplicado es una fusión permanente de ficheros fuente, sin modificación de los originales, y el resultado conserva la cuantización del checkpoint de origen.

## Capacidades
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el campo de idiomas no está disponible.
- La única capacidad técnica inferible del artefacto es la de servir pesos fusionados con el esquema de cuantización descrito (int8 tensorwise grupo 256 más BF16 en el refinador de tokens).

## Casos de uso
- Despliegue de un checkpoint ya fusionado: el repositorio permite cargar un artefacto único sin aplicar el proceso de fusión, siempre que el runtime soporte cuantización int8 tensorwise con grupos de 256 y BF16 mixto.
- Evaluación interna de cuantización: útil para comparar el comportamiento del esquema int8 grupo 256 frente al checkpoint original en las mismas 200 proyecciones, manteniendo 8 proyecciones en BF16.
- Reproducción de experimentos: al no modificarse los ficheros fuente, sirve como referencia fija para reproducir resultados obtenidos con el checkpoint original.
- Archivado de derivados: almacena de forma permanente la fusión para evitar repetir el proceso de merge en entornos con trazabilidad.
- Pruebas de integración de runtimes: permite verificar que un motor de inferencia carga correctamente pesos mixtos int8/BF16 con grupos de 256.
- Base para auditoría de licencias: el repositorio obliga a documentar los términos del modelo y adaptadores originales antes de redistribuir, por lo que sirve como caso de control de cumplimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Como referencia de tamaño, el repo ocupa 21,0 GB, por lo que la carga de los pesos requiere al menos ese orden de memoria, sin datos de activaciones ni de cache KV.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; con 21,0 GB de pesos no cabe en GPU de 16 GB sin cuantización adicional y tampoco está confirmado que quepa en 24 GB una vez añadidos activaciones y cache KV.
- Opciones de despliegue: no disponible. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni el formato de pesos lo permite verificar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información que identifique el modelo fuente ni modelos comparables de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mioesmio | no disponible | no disponible | no disponible | other | repositorio privado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no documenta arquitectura, tamaño de parámetros, contexto ni idiomas, por lo que no es posible evaluar su idoneidad sin revisar el modelo fuente.
- Licencia "other": las condiciones no están especificadas en el repositorio y dependen de los términos del modelo y de los adaptadores originales.
- El autor advierte explícitamente de revisar las licencias y términos upstream antes de cambiar la visibilidad del repositorio o redistribuir los ficheros.
- El repositorio figura como privado en la model card; su disponibilidad pública puede cambiar sin aviso.
- No hay información sobre sesgos, riesgo de alucinación ni calidad en producción.
- Al conservar cuantización int8 tensorwise con grupos de 256, puede existir pérdida de precisión frente al checkpoint original en las 200 proyecciones cuantizadas, aunque no hay mediciones publicadas.
- No se declara compatibilidad de formato con motores de inferencia habituales, lo que puede bloquear su despliegue directo.
- Con 0 descargas y 0 likes, no existe evidencia de uso ni validación por terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/miosecreto/mioesmio
- Modelo fuente: no disponible
- Adaptadores originales: no disponible
- Paper: no disponible
- Blog o demo: no disponible
