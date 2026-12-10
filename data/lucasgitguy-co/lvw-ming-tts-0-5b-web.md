# Lucasgitguy-co/LvW-Ming-TTS-0.5B-web

## Resumen

LvW-Ming-TTS-0.5B-web es una compilación del modelo de síntesis de voz LvW-Ming-TTS-0.5B al formato de bundle de fusor-ai, pensado para ejecutarse en el navegador mediante el runtime ming-wasm sobre WebAssembly. Lo publica el usuario Lucasgitguy-co y no se trata de un checkpoint nuevo de PyTorch ni de safetensors, sino de una conversión cuantizada del modelo base que solo carga en el runtime ming-wasm. El objetivo es permitir inferencia de texto a voz totalmente en el dispositivo (CPU del cliente), sin enviar datos a ningún servidor.

El bundle emplea el perfil `mix`: capas del LLM y decodificador VAE a 4 bits, y cabezal de flujo, agregador y embeddings a 7 bits. El repositorio ocupa 0,9 GB e incluye un `manifest.json` con cada tensor y parte junto a su hash BLAKE3 para verificación de integridad. La licencia es MIT.

La relevancia práctica es limitada: la propia model card declara que la puerta de release ha fallado. En el conjunto de test retenido, el error medio es del 7,11 % frente al 6,99 % del modelo base, hay 3 fallos de parada frente a 2 sobre 420, y el idioma español empeora más de lo permitido. Además, la comprobación de formato nativo también falla (8,23 % de error medio frente al 6,91 % del modelo PyTorch). El autor recomienda usar el modelo base para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada del modelo base LvW-Ming-TTS-0.5B: LLM con decodificador VAE y cabezal de flujo (flow matching) |
| Parametros totales | 0,5B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Perfil `mix`: 4 bits (capas LLM y decodificador VAE), 7 bits (cabezal de flujo, agregador y embeddings) |
| Idiomas soportados | No disponible en la información proporcionada; los tests mencionan inglés, chino y español |
| Licencia | MIT |
| Formato de pesos | Bundle propietario de fusor-ai (formato 1), no safetensors ni GGUF; solo carga en ming-wasm |
| Tamano del repositorio | 0,9 GB |
| Runtime | ming-wasm (WebAssembly, ejecución en CPU del navegador) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base más allá de los componentes que menciona la model card: capas de un LLM, un decodificador VAE, un cabezal de flujo, un agregador y embeddings. La presencia de un cabezal de flujo sugiere un esquema de generación tipo flow matching para la síntesis de audio, aunque no se especifica el diseño completo.

Respecto al entrenamiento, la información proporcionada no incluye número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de compilación: se usó el CLI `ming compile` de ming-wasm en el commit `7252aa5` (fusor-ai 0.1.2), que genera bundles en formato 1. Las versiones más recientes de ming-wasm (fusor-ai 0.1.3 o superior) solo leen formato 2, por lo que este bundle no es compatible con runtimes nuevos. El repositorio incluye directorios `calibration/` y `training/` con explicaciones sobre calibración y ajuste fino, y la herramienta lvw-calibrate.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, ejecutada íntegramente en el navegador mediante WebAssembly.
- Ejecución en el dispositivo: el audio se genera en la CPU del cliente y el texto introducido no sale de la página.
- Clonación de voz y voces integradas, heredadas del modelo base (según la sección de uso responsable).
- Verificación de integridad del bundle mediante hashes BLAKE3 en `manifest.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multimodalidad más allá del audio.
- Cobertura multilingüe: los tests de evaluación incluyen inglés, chino y español, pero no se detalla la lista completa de idiomas.

## Casos de uso

- Demostración interactiva en navegador: cargar el bundle en la página pública de ming-wasm para probar la síntesis de voz sin instalar nada, útil para evaluar la calidad antes de decidir si usar el modelo base.
- Prototipado de interfaces de voz privadas: integrar el runtime en una aplicación web donde el texto del usuario no debe salir del dispositivo, aprovechando la ejecución local en WebAssembly.
- Pruebas de concepto de TTS sin backend: validar flujos de lectura en voz alta en una web estática, aceptando la pérdida de calidad respecto al modelo PyTorch.
- Investigación sobre despliegue en el borde: estudiar el rendimiento y la calidad de un TTS cuantizado a 4 y 7 bits ejecutado en CPU del cliente.
- Verificación de pipelines de compilación: usar el bundle y su `manifest.json` como referencia para probar la herramienta `ming compile` y la validación por hash BLAKE3.
- Educación y divulgación: mostrar cómo funciona un TTS on-device en el navegador con fines didácticos, etiquetando siempre el audio como sintético.

## Benchmarks y rendimiento

Los únicos datos publicados son las pruebas de aceptación del autor, no benchmarks estándar de TTS.

| Prueba | Base | Este modelo | Resultado |
|---|---|---|---|
| Error medio (test retenido) | 6,99 % | 7,11 % | Falla (debe ser menor que la base) |
| Fallos de parada | 2/420 | 3/420 | Falla (no debe ser mayor) |
| Idiomas con empeoramiento > 10 % (+0,5 pt) | — | Español peor | Falla |
| Comprobación de formato nativo (30 frases en/zh) | 6,91 % (PyTorch) | 8,23 % (ming say) | Falla (límite: 10 % + 0,5 pt) |

No se han publicado resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K, no aplicables a un TTS) ni métricas de calidad perceptual (MOS) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el caso principal, ya que el modelo se ejecuta en CPU mediante WebAssembly; el bundle ocupa 0,9 GB en disco o memoria al cargarse.
- GPU: no se requiere GPU para el runtime ming-wasm; no se documentan requisitos para ejecución nativa.
- GPU de consumo: irrelevante para el despliegue en navegador; no hay datos sobre ejecución con CUDA.
- Despliegue: exclusivamente mediante el runtime ming-wasm (formato de bundle 1). No es compatible con vLLM, llama.cpp, Ollama ni TGI, y no carga en PyTorch ni safetensors.
- Latencia y throughput: no disponibles. Al ejecutarse en CPU del cliente, el rendimiento dependerá del dispositivo del usuario.
- Nota de compatibilidad: los runtimes ming-wasm basados en fusor-ai 0.1.3 o superior solo leen formato 2, por lo que este bundle requiere un runtime antiguo o recompilar desde el checkpoint con el perfil `mix`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Ming-TTS-0.5B-web (este) | 0,5B | No disponible | Bundle fusor-ai, solo ming-wasm | MIT | Release gate fallido; calidad inferior a la base |
| LvW-Ming-TTS-0.5B (base) | 0,5B | No disponible | PyTorch (checkpoint nativo) | MIT (heredada) | Recomendado por el autor para uso real |
| Otros TTS on-device | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de terceros en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que la puerta de release ha fallado: el modelo no supera al base en el test retenido y empeora en español.
- La comprobación de formato nativo también falla: 8,23 % de error medio frente al 6,91 % del modelo PyTorch en las mismas frases.
- Solo carga en el runtime ming-wasm en formato de bundle 1; no es un checkpoint de PyTorch ni safetensors y no funciona con herramientas estándar de inferencia.
- Incompatibilidad con versiones recientes de ming-wasm (fusor-ai 0.1.3 o superior), que solo leen formato 2.
- Riesgo de alucinación y errores de pronunciación inherentes a un TTS cuantizado; no se documentan sesgos específicos.
- Cobertura de idiomas no documentada; los tests indican degradación en español.
- La clonación de voz y las voces integradas deben usarse solo con consentimiento y para fines legítimos; no se debe suplantar a personas reales ni engañar, y el audio sintético debe etiquetarse como tal.
- Licencia MIT permite uso comercial, pero la calidad demostrada desaconseja su uso en producción; el autor recomienda el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-web
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B
- Demo en navegador: https://ming-wasm.fusor.build/?model=https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-web/resolve/main/
- Runtime ming-wasm: https://github.com/fusor-rs/ming-wasm
- Librería fusor-ai: https://github.com/fusor-rs/fusor-ai
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
