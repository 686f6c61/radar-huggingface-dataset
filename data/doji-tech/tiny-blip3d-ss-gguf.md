# doji-tech/tiny-blip3d-ss-gguf

## Resumen

`tiny-blip3d-ss-gguf` es un artefacto de pesos aleatorios publicado por `doji-tech` con el objetivo exclusivo de servir como fixture de pruebas para la librería `tools.doji.blip-3d`. No es un modelo entrenado: la propia model card indica que los pesos son aleatorios y que las estructuras que genera son ruido. Su interés es de ingeniería, no de capacidades: replica el layout de ficheros GGUF del proyecto BLIP-3D de `julienkay` para validar pipelines de carga, conversión y ejecución.

El repositorio contiene dos ficheros GGUF que empaquetan una torre de estructura dispersa (`SparseStructureFlowModel` de TRELLIS.2), el conector de condicionamiento de BLIP-3D y la tabla de códigos de vista, con los nombres de tensor de `Blip3DTower`. El total de parámetros declarado en los metadatos del Hub es de 533.992, lo que lo sitúa en la categoría de modelo minúsculo.

Su relevancia es acotada: aparece en el ecosistema como ejemplo reproducible de cómo se estructura un GGUF multimodal 3D para BLIP-3D, útil para desarrolladores que integren o depuren ese formato. No debe emplearse en producción ni para evaluar calidad generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de estructura dispersa BLIP-3D sobre `SparseStructureFlowModel` de TRELLIS.2 (flow matching) con conector de condicionamiento y tabla de códigos de vista |
| Parametros totales | 533.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16/BF16 (fichero base) y Q8_0 para los pesos lineales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`tiny_blip3d_ss.gguf`, `tiny_blip3d_ss_q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la torre de estructura dispersa de BLIP-3D: un `SparseStructureFlowModel` de TRELLIS.2 (prefijo `flow.*`) que modela la estructura 3D dispersa mediante flow matching, un conector de condicionamiento (`connector.*`) que proyecta las representaciones del codificador visual hacia el espacio del modelo generativo, y una tabla de códigos de vista (`views.table`). Los nombres de tensor coinciden con los esperados por `Blip3DTower`, de modo que el fichero es intercambiable a nivel de layout con los GGUF oficiales de `julienkay/BLIP-3D-gguf`.

No hubo entrenamiento: los pesos son inicializaciones aleatorias generadas por el script `tools/tiny_pipelines/make_tiny_ss.py` del repositorio `julienkay/tools.doji.blip-3d`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de alineación (RLHF/DPO), porque no existe tal proceso. La única innovación técnica relevante es la de empaquetar en un único GGUF los tres componentes de la torre con la nomenclatura de tensor esperada por el runtime.

## Capacidades

- Carga y ejecución como fixture de pruebas en `tools.doji.blip-3d`.
- Validación de parsers y cargadores GGUF con layout BLIP-3D.
- Generación de estructuras 3D dispersas de prueba (salida ruido, sin valor semántico).
- Verificación de cuantización Q8_0 frente a pesos en precisión completa.
- Comprobación de nombres de tensor y compatibilidad con `Blip3DTower`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Pruebas unitarias de cargadores GGUF: sirve como fichero de entrada determinista y de tamaño mínimo para verificar que un parser lee correctamente `flow.*`, `connector.*` y `views.table` sin depender de los pesos completos de BLIP-3D.
- Integración continua de `tools.doji.blip-3d`: el repositorio de herramientas referencia estos ficheros en sus tests, de modo que cualquier cambio en el runtime puede validarse en segundos con un artefacto de menos de 1 MB.
- Desarrollo de conversores GGUF: permite comprobar que una herramienta de conversión emite los nombres de tensor y las cabeceras esperadas por `Blip3DTower` antes de aplicarla a los pesos reales.
- Validación de cuantización Q8_0: comparar `tiny_blip3d_ss.gguf` con `tiny_blip3d_ss_q8_0.gguf` permite verificar que el pipeline de cuantización mantiene shapes y tipos de tensor coherentes.
- Documentación y ejemplos de formato: útil como muestra mínima del layout de un GGUF multimodal 3D para artículos técnicos o tutoriales sobre BLIP-3D.
- Pruebas de regresión de memoria y latencia: al tener 533.992 parámetros, permite medir el overhead fijo del runtime (carga de grafo, asignación de buffers) sin que el coste de los pesos lo enmascare.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios, cualquier métrica de calidad sería carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cualquiera de las dos cuantizaciones (533.992 parámetros).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, incluida una iGPU o incluso en un contenedor sin acelerador.
- Opciones de despliegue: el runtime de `tools.doji.blip-3d` sobre GGUF; no se ha documentado soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al ser un fixture de pruebas, lo relevante es el overhead del cargador, no el rendimiento del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `doji-tech/tiny-blip3d-ss-gguf` | 533.992 | no disponible | Fixture de pruebas GGUF BLIP-3D | MIT | Hugging Face |
| `julienkay/BLIP-3D-gguf` | no disponible | no disponible | Pesos reales BLIP-3D en GGUF | no disponible | Hugging Face |
| Otros fixtures `tiny-random` del Hub | variable (muy pocos) | no disponible | Pruebas de carga de arquitecturas | variable | Hugging Face |

La comparativa relevante es con los GGUF reales de `julienkay/BLIP-3D-gguf`: comparten layout de tensor y nomenclatura, pero este artefacto sustituye los pesos entrenados por ruido para reducir el tamaño y hacer viables los tests.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier salida generada es ruido y no debe interpretarse como resultado del modelo.
- No es apto para producción, demos ni evaluación de calidad.
- No dispone de capacidades de lenguaje, visión general ni tool calling.
- La licencia MIT permite uso comercial del artefacto, pero su naturaleza de fixture lo hace irrelevante en ese contexto.
- El campo `pipeline` no está definido en el Hub y los idiomas no están declarados.
- La librería declarada (`trellis2`) es específica del ecosistema de generación 3D; no es portable a runtimes de LLM.
- El repositorio figura con tamaño 0.0 GB en los metadatos, coherente con un artefacto de menos de 1 MB.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-blip3d-ss-gguf
- Repositorio de herramientas: https://github.com/julienkay/tools.doji.blip-3d
- Referencia de layout GGUF: https://huggingface.co/julienkay/BLIP-3D-gguf
