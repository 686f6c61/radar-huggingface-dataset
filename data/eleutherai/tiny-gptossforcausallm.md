# EleutherAI/tiny-GptOssForCausalLM

## Resumen

`EleutherAI/tiny-GptOssForCausalLM` es un modelo de juguete con inicialización aleatoria, creado por EleutherAI para las pruebas automáticas de su herramienta `bergson`. Se trata de una copia de `trl-internal-testing/tiny-GptOssForCausalLM` en la revisión `cb95c03d6ab62791e09ef922fc28856d18b45909`, fijada para garantizar que los tests no se rompan si el repositorio original cambia, se renombra o se elimina.

No es un modelo entrenado ni utilizable para generación de texto real: reproduce la arquitectura `GptOssForCausalLM` (una configuración `gpt_oss` en la librería `transformers`) con pesos aleatorios y un tamaño de repositorio de 0,1 GB. Su relevancia es exclusivamente como infraestructura de pruebas unitarias y de integración.

El repo está etiquetado con `testing`, `text-generation`, `conversational`, `mxfp4` y `endpoints_compatible`. Los recuentos de parámetros no están verificados y no deben usarse para inferir requisitos de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `GptOssForCausalLM` (familia `gpt_oss` de `transformers`) |
| Parámetros totales | no disponible (recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (etiqueta `mxfp4` presente en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la clase `GptOssForCausalLM` de la librería `transformers`, con tipo de modelo `gpt_oss`. El modelo es una inicialización aleatoria: no se ha llevado a cabo entrenamiento, ajuste fino, RLHF ni DPO. El tamaño del repositorio es de 0,1 GB y el recuento de parámetros no está verificado en la información disponible.

La única función del repositorio es servir de fixture en la batería de pruebas de `bergson` de EleutherAI. La model card pide explícitamente no renombrar, eliminar ni reemplazar sus archivos, ya que los tests lo cargan por nombre.

## Capacidades

- Carga en `transformers` con la clase `GptOssForCausalLM` y la configuración `gpt_oss`.
- Ejecución de tests unitarios y de integración de la librería `bergson`.
- Comprobación de pipelines de `text-generation` y modo `conversational` a nivel de API.
- No tiene capacidades reales de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; sus salidas son incoherentes por construcción.

## Casos de uso

- Pruebas unitarias en `bergson`: el repositorio se carga por nombre para verificar que el pipeline completo (descarga, instanciación y forward pass) funcione sin depender del repo de TRL.
- Integración continua: permite ejecutar tests de modelos grandes en segundos, sin pesos reales ni GPU, validando cambios en el codigo de carga.
- Pruebas de compatibilidad de `transformers`: comprobar que la clase `GptOssForCausalLM` y las claves de configuración `gpt_oss` se resuelven correctamente en distintas versiones.
- Validación de pipelines `endpoints_compatible`: el tag indica que se usa para verificar el formato de inferencia expuesto por endpoints.
- Pruebas de cuantización MXFP4: el tag `mxfp4` sugiere su uso como fixture para validar rutas de carga con ese formato.
- Desarrollo de utilidades de evaluación: permite probar cargadores, tokenizadores y wrappers de evaluación sin consumir recursos de cómputo relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 0,1 GB, por lo que cabe en CPU y en cualquier GPU de consumo.
- No se requieren GPU específicas; no hay datos de latencia ni throughput publicados.
- Despliegue posible con `transformers` en la misma línea que el resto de modelos de la librería; no hay instrucciones ni configuraciones publicadas para vLLM, llama.cpp, Ollama o TGI.
- No usar ninguna estimación de VRAM basada en los recuentos de parámetros del repo, ya que no están verificados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenado | Licencia | Uso previsto |
|---|---|---|---|---|---|
| `EleutherAI/tiny-GptOssForCausalLM` | no verificado | no disponible | No | no disponible | Tests |
| `trl-internal-testing/tiny-GptOssForCausalLM` | no verificado | no disponible | No | no disponible | Tests |
| `openai/gpt-oss` (familia de referencia) | no disponible en la información | no disponible | Sí | no disponible | Producción |

La única alternativa directamente comparable es el repositorio original de TRL del que este es copia; no existe comparativa de rendimiento posible al no estar entrenado ninguno de los dos.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: cualquier salida es ruido y no debe interpretarse como respuesta.
- No entrenado; no es apto para producción ni para evaluación de capacidades.
- Licencia no disponible: no hay autorización explícita de uso comercial.
- Los recuentos de parámetros no están verificados; no inferir tamaño, VRAM ni rendimiento a partir de ellos.
- El repo está pensado para pruebas: si se modifica, se renombra o se elimina, los tests de `bergson` que lo consumen fallarán.
- Idiomas y composición de datos no disponibles porque no hay datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EleutherAI/tiny-GptOssForCausalLM
- Repositorio original de TRL: https://huggingface.co/trl-internal-testing/tiny-GptOssForCausalLM
- Repositorio `bergson`: https://github.com/EleutherAI/bergson
