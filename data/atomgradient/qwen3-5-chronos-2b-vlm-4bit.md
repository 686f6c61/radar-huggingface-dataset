# AtomGradient/Qwen3.5-Chronos-2B-VLM-4bit

## Resumen

Qwen3.5-Chronos-2B-VLM-4bit es un paquete de pesos cuantizados en 4 bits publicado por el usuario AtomGradient que adapta los pesos de Qwen/Qwen3.5-2B para su uso como modelo de vision-lenguaje (VLM) sobre el runtime propietario Chronos 0.6.16, con backend Apple Metal. No es un modelo entrenado desde cero, sino una conversión de pesos: el autor indica explicitamente que el paquete "adapta" los pesos originales de Qwen3.5-2B para el backend mencionado.

El repo ocupa 1,8 GB y contiene ficheros safetensors en formato 4-bit junto con ficheros puente `.v9rk` para funcionalidades opcionales de memoria del SDK Chronos. La nomenclatura "2B" sugiere un modelo de aproximadamente 2.000 millones de parametros, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni los requisitos de VRAM a partir de el.

Su relevancia es limitada: se trata de un paquete con 4 descargas y 0 likes, creado en diciembre de 2026, sin model card tecnica detallada, sin licencia declarada y sin resultados de benchmarks. Resulta util unicamente para quien ya utilice el SDK chronos-infer 0.6.16 en Apple Silicon y necesite inferencia VLM cuantizada a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los tags indican qwen3_5 y vlm; se desconoce la arquitectura exacta del componente de vision) |
| Parametros totales | No disponible (el nombre indica 2B, recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (safetensors 4-bit); no se detalla el esquema exacto (GPTQ, AWQ, bitsandbytes u otro) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (4-bit) + ficheros puente .v9rk |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card solo indica que el paquete adapta los pesos de Qwen/Qwen3.5-2B para el backend Apple Metal de Chronos 0.6.16, y que incorpora capacidades de vision ("safetensors 4-bit + vision on Apple Metal").

Los tags del repositorio (`qwen3_5`, `chronos`, `on-device`, `vlm`, `4-bit`) confirman que se trata de una adaptacion de un modelo de la familia Qwen3.5 con modulo de vision, orientada a ejecucion en dispositivo. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.). Los ficheros `.v9rk` que acompanan al modelo habilitan funcionalidades opcionales de memoria del SDK Chronos, pero su funcionamiento no se describe.

## Capacidades

- Descripcion de imagenes y respuesta a preguntas sobre imagenes: la model card muestra un ejemplo de `describe("What is printed on this sign?", image_path="sign.png")`, es decir, lectura de texto en imagenes (OCR basico) y comprension visual general.
- Generacion de texto condicionada por imagen mediante la API `VLMSession` del SDK chronos-infer.
- Ejecucion en dispositivo sobre Apple Metal (Apple Silicon), con pesos cuantizados a 4 bits.
- Funcionalidades opcionales de memoria del SDK a traves de los ficheros puente `.v9rk`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni capacidades multilingues especificas.

## Casos de uso

- Lectura de carteles y senales en aplicaciones moviles o de escritorio en macOS: el ejemplo oficial del autor pregunta que pone en un cartel (`sign.png`), por lo que el modelo sirve para OCR ligero y descripcion de escenas en local sin enviar imagenes a la nube.
- Asistencia de accesibilidad en dispositivo: describir imagenes para usuarios con discapacidad visual en una app de Apple Silicon, aprovechando que la inferencia ocurre en Metal sin conexion.
- Clasificacion y etiquetado de imagenes en lotes pequenos: procesar capturas o fotos en un flujo local para generar descripciones o etiquetas antes de indexarlas en un buscador interno.
- Prototipado de interfaces conversacionales multimodales: usar `VLMSession` para validar rapidamente un asistente que responde preguntas sobre capturas de pantalla en un entorno de desarrollo macOS.
- Verificacion de documentos escaneados en local: comprobar que un formulario o recibo contiene el texto esperado sin salida de datos del dispositivo, adecuado para entornos con requisitos de privacidad.
- Demostraciones y pruebas de integracion del SDK Chronos: el paquete sirve como fixture para probar la API `VLMSession.open_apple`, el manifiesto de ficheros con checksums SHA-256 y la carga de ficheros `.v9rk`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo pesa 1,8 GB, pero el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.
- GPU recomendadas: Apple Silicon con soporte Metal (el backend declarado es Apple Metal). No se especifican modelos concretos (M1, M2, M3, M4) ni requisitos minimos de memoria unificada.
- GPU consumer NVIDIA: no soportadas por el backend declarado (`open_apple`).
- Opciones de despliegue: exclusivamente el SDK `chronos-infer==0.6.16` mediante `VLMSession.open_apple`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-2B-VLM-4bit | No disponible (nombre indica 2B) | No disponible | No disponible | safetensors 4-bit + .v9rk | Hugging Face, 4 descargas |
| Qwen/Qwen3.5-2B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| Alternativas VLM de ~2B en 4 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni obligaciones de atribucion mas alla de la referencia a NOTICE.md, que no se ha podido consultar. No debe usarse en produccion sin aclarar la licencia.
- Dependencia de un SDK propietario: solo funciona con `chronos-infer==0.6.16` y el backend Apple Metal; no es portable a otros runtimes de inferencia.
- Paquete sin validacion de la comunidad: 4 descargas, 0 likes, creado y actualizado en diciembre de 2026, sin benchmarks ni evaluaciones publicadas.
- Recuento de parametros sin verificar: el tamano real del modelo y sus requisitos de memoria no estan confirmados.
- Riesgo de alucinacion: no evaluado; al ser una adaptacion de pesos de un modelo de ~2B cuantizado a 4 bits, es esperable una precision inferior a la del modelo original en tareas de lectura de texto en imagenes.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar conversaciones multi-turno o documentos largos.
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision, como OCR de texto pequeno o razonamiento numerico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-VLM-4bit
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-2B
- Aviso de atribucion de pesos: NOTICE.md dentro del repositorio (no se ha podido consultar su contenido)
