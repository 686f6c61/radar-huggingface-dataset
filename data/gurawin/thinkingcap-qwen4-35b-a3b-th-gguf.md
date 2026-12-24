# Gurawin/ThinkingCap-Qwen4-35B-A3B-TH-GGUF

## Resumen
ThinkingCap-Qwen4-35B-A3B-TH-GGUF es un ajuste fino en cuantizacion GGUF pensado para tailandes, derivado de `bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF` y publicado por el usuario Gurawin. Su proposito concreto es corregir un defecto del modelo base: la fuga de caracteres en scripts extranjeros (principalmente chino) en respuestas en tailandes. Para ello aplica un parche de reparacion de la cabeza de salida denominado Wisp Rank-3, que segun la model card elimina el 100 % de las fugas de CJK y otras escrituras foraneas en 100 indicaciones de prueba en tailandes.

El modelo sigue una arquitectura Mixture-of-Experts con etiqueta nominal de 35B y aproximadamente 3B de parametros activos, aunque los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos. Se distribuye en cuantizaciones IQ3_XXS y Q3_K_XL, con un proyector de vision `mmproj` en f16, y admite una ventana de contexto de 262.144 tokens segun el ejemplo de despliegue incluido. Los idiomas declarados son tailandes (th) e ingles (en), bajo licencia Apache 2.0.

Su relevancia ahora radica en el nicho de agentes de IA y LLM locales en hardware de consumo: el autor publica un despliegue verificado en una GPU AMD Radeon RX 9070 XT de 16 GB de VRAM con 32 GB de RAM DDR5 y una velocidad media de 49,48 tok/s, con decodificacion especulativa (DFlash 2) y un shard adicional de tipo Engram. El repositorio ocupa 49,2 GB y no registra descargas ni likes en los metadatos disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); tamano nominal 35B-A3B, no se detalla el numero de expertos ni el tipo de atencion |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el nombre del modelo indica 35B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B |
| Longitud de contexto | 262.144 tokens en el ejemplo de despliegue conggurado (`-c 262144`) |
| Tipos de cuantizacion | GGUF IQ3_XXS (16,15 GB + shard de 10,73 GB) y Q3_K_XL (18,15 GB + shard de 10,73 GB); proyector de vision en f16 (0,84 GB) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en dos shards por cuantizacion, mas `mmproj` GGUF para vision |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos heredado del modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF`, con un total nominal de 35B y unos 3B de parametros activos por paso. Los metadatos del repositorio declaran 56.376.690.560 parametros de pesos, cifra que no concuerda con la nomenclatura del nombre y que el autor no explica. El modelo incluye un componente denominado Engram, del que se distribuye un segundo shard de consulta (`Engram lookup shard 2`) en ambas cuantizaciones, y un proyector multimodal `mmproj` en f16 que habilita la entrada de imagenes.

El entrenamiento del modelo base no esta documentado en la informacion proporcionada: no se indican el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Lo que si se describe es la intervencion realizada sobre el modelo base: un parche en el espacio de pesos denominado Wisp Rank-3 con presupuesto cero (`--budget 0`), aplicado sobre la cabeza de salida (`qwen4_thai_fix.wisp`), orientado a suprimir la generacion de caracteres chinos y de otras escrituras foraneas durante la generacion en tailandes. Segun el autor, la validacion se realizo con 100 indicaciones en tailandes repartidas en cinco bloques (Long-Form 25, Everyday 20, Tech & Science 20, B2B & Printing 20, Structured & Reasoning 15) con `temp=0.6`, `top_p=0.95`, `presence_penalty=1.5` y `max_tokens=2048`.

## Capacidades
- Generacion de texto en tailandes e ingles, con un parche especifico para eliminar fugas de caracteres CJK y de otros scripts extranjeros en las respuestas en tailandes.
- Razonamiento estructurado y de tipo agente, segun los bloques de evaluacion usados (Structured & Reasoning) y la etiqueta `ai-agent`.
- Generacion de codigo y llamada a herramientas: la model card menciona explicitamente tareas de escritura de codigo y de llamada a herramientas (`Tools`) entre los casos de uso recomendados.
- Vision: el repositorio incluye un proyector `mmproj` en f16 y la pipeline declarada es `image-text-to-text`, lo que permite leer imagenes dentro de la entrada conversacional.
- Capacidad conversacional multi-turno, con correlacion `conversational` en los metadatos.
- Compatibilidad con decodificacion especulativa DFlash 2, con una publicacion concreta de `llama.cpp` modificada para Vulkan en AMD.
- Redaccion de textos largos y tareas empresariales B2B, segun los bloques de evaluacion Long-Form y B2B & Printing.
- Capacidad de razonamiento en modo pensamiento segun la terminologia del modelo (etiquetas think), aunque la model card no detalla su comportamiento.

## Casos de uso
- Atencion al cliente en tailandes: el modelo permite conversaciones multi-turno con una ventana declarada de 262.144 tokens, por lo que puede mantener el historial completo de una incidencia larga sin truncar, y el parche de salida evita que aparezcan caracteres chinos que degradan la calidad percibida en produccion.
- Agentes locales con llamada a herramientas: puede ejecutarse con `llama-server` y el formato de `/chat/completions`, lo que permite conectar el modelo a herramientas de automatizacion (lectura de archivos, consultas a APIs) en entornos con GPU AMD de 16 GB.
- Generacion y revision de codigo asistida: el modelo declara soporte de escritura de codigo y de llamada a herramientas, adecuado para asistencia de desarrollo en local con datos que no salen de la maquina.
- Lectura de imagenes y documentos escaneados: la pipeline `image-text-to-text` junto al `mmproj` f16 permite pasar imagenes junto con consignas en tailandes, por ejemplo capturas de pantalla o formularios.
- Redaccion de contenido largo en tailandes: los bloques Long-Form y Everyday de la evaluacion muestran que el modelo esta ajustado para generar articulos extensos en tailandes sin contaminacion con otras escrituras.
- Soporte empresarial B2B y documentacion tecnica: el autor lo recomienda para trabajos de negocio y, concretamente, para un caso de repuestos de impresion offset, lo que lo hace apropiado para generar fichas tecnicas y manuales en tailandes.
- Despliegue en entornos sin nube: el autor reporta 49,48 tok/s en una RX 9070 XT de 16 GB con 32 GB de RAM, lo que hace viable ejecutarlo en estaciones de trabajo modestas y con requisitos de privacidad estrictos.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son la comparativa antes y despues del parche en 100 indicaciones en tailandes, sobre un modelo cuantizado IQ3_XXS, con decodificacion especulativa DFlash 2 (790 MB) en una AMD Radeon RX 9070 XT de 16 GB con 32 GB de DDR5.

| Version | Respuestas con fugas | Caracteres CJK | Caracteres de otras escrituras | Velocidad media |
|---|---|---|---|---|
| IQ3_XXS (antes) | 88/100 (88 %) | 704 | 129 | 48,64 tok/s |
| TH-IQ3_XXS (despues) | 0/100 (0 %) | 0 (-100 %) | 0 (-100 %) | 49,48 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La version Q3_K_XL no dispone de resultado de la prueba de 100 indicaciones segun la model card.

## Requisitos de hardware
- VRAM estimada: IQ3_XXS ocupa 16,15 GB para el primer shard y 10,73 GB para el shard Engram; Q3_K_XL ocupa 18,15 GB y 10,73 GB respectivamente; el `mmproj` f16 anade 0,84 GB.
- Despliegue verificado por el autor: AMD Radeon RX 9070 XT con 16 GB de VRAM y 32 GB de DDR5, con los expertos de FFN descargados a CPU (`-ot "per_layer_token_embd=CPU,ffn_.*_exps=CPU"`) y 9.216 MiB de cache de MoE configurada.
- En una GPU de 16 GB el modelo completo no cabe: el reparto entre VRAM y RAM del sistema es obligatorio segun la configuracion publicada. El tamano total del repositorio (49,2 GB) indica que conviene disponer de una unidad con al menos 50 GB libres.
- GPU recomendadas: no se han publicado pruebas con NVIDIA (A100, H100, RTX 4090) ni con otras AMD; el unico hardware validado es la RX 9070 XT.
- Opciones de despliegue: Magnitude (importa la carpeta IQ3_XXS o Q3_K_XL junto con `mmproj` y detecta DFlash 2), y `llama.cpp` mediante una compilacion modificada para Vulkan en AMD con soporte de TurboQuant+ (`turbo4`), DFlash 2 y `--moe-cache-mib`, publicada en el repositorio `z9wins/llama-cpp-turboquant` (tag `tqp-pr430-rx9070xt-vulkan`). No hay informacion sobre vLLM, Ollama ni TGI.
- Latencia y throughput: 49,48 tok/s de media en la configuracion anterior; el ejemplo de servidor usa contexto de 262.144 tokens, un unico slot (`-np 1`), atencion Flash (`-fa on`) y atencion cuantizada `turbo4`.
- Integridad de ficheros: el autor publica los SHA-256 del primer shard de cada cuantizacion (`5cfe2cef...` para TH-IQ3_XXS y `983e90b4...` para TH-Q3_K_XL), recomendables de verificar antes de desplegar.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-TH-GGUF (este) | 35B nominales / 3B activos (56,38B en metadatos) | 262.144 tokens en configuracion | 0/100 fugas CJK en 100 indicaciones tailandesas; 49,48 tok/s en RX 9070 XT | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF (base) | Igual que el anterior | No disponible | 88/100 respuestas con fugas CJK o extranjeras en la prueba del autor | Apache 2.0 | GGUF en Hugging Face |
| centillex/Qwen4-35B-A3B-TH-GGUF | Igual que el anterior | No disponible | No disponible (proveedor del script Wisp y de las activaciones) | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE de aproximadamente 35B con cuantizacion GGUF y enfoque en tailandes) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; el ajuste se limita a un parche sobre la cabeza de salida, por lo que los sesgos del modelo base persisten.
- Riesgo de alucinacion: inherente a un modelo de 35B con 3B activos y sin evaluacion publicada de exactitud factual; la prueba de 100 indicaciones solo mide fugas de escritura, no correccion.
- Idiomas: los unicos idiomas declarados son tailandes e ingles. El parche suprime la generacion de caracteres foraneos, lo que puede perjudicar tareas que requieran escribir nombres, citas o codigo con esos caracteres.
- Discrepancia de parametros: el nombre indica 35B y los metadatos del Hub declaran 56.376.690.560 parametros; el autor no aclara la diferencia.
- Rendimiento solo validado en una configuracion muy concreta (RX 9070 XT, Vulkan, DFlash 2, `lambda` especifica de `llama.cpp` modificada, atencion `turbo4`, reparto de MoE en CPU). No hay datos con NVIDIA ni con backends estandar.
- El ejemplo de despliegue incluye un fichero auxiliar `dflash2-Qwen4-35B-A3B-Q8_0.gguf` que no figura en la tabla de archivos del repositorio; habria que localizarlo aparte para reproducir la decodificacion especulativa.
- La cuantizacion Q3_K_XL no tiene resultado publicado en la prueba de 100 indicaciones, por lo que su comportamiento respecto a las fugas no esta verificado.
- Adopcion: 0 descargas y 0 likes en los metadatos; el repositorio se creo y actualizo en la misma fecha, lo que indica una publicacion muy reciente y sin validacion independiente.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligaciones de atribucion y de incluir el aviso de licencia; las licencias de Magnitude, del fork de `llama.cpp` y de Wisp (MIT) deben revisarse por separado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Gurawin/ThinkingCap-Qwen4-35B-A3B-TH-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Repositorio del modelo tailandes previo: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Build de `llama.cpp` para AMD Vulkan con TurboQuant+ y DFlash 2: https://github.com/z9wins/llama-cpp-turboquant/releases/tag/tqp-pr430-rx9070xt-vulkan
- Wintertech: https://wintertech.co.th/
- Wintertech Thru: https://www.wtthru.co.th/th/
