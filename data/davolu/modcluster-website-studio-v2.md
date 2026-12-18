# davolu/modcluster-website-studio-v2

## Resumen

ModCluster Website Studio v2 es un paquete de tres modelos generativos compactos desarrollados por davolu para la generacion de sitios web completamente offline en el navegador. A diferencia de la mayoria de los modelos generativos actuales, no utilizan arquitectura Transformer: son modelos recurrentes de tipo Residual GRU con SwiGLU FFN y sin self-attention, lo que les da un estado recurrente de coste O(1) por token y los hace viables en CPU de portatil o movil en TypeScript/JavaScript puro, sin WASM ni GPU.

El paquete combina tres especialistas: un copywriter generativo (33,5 M de parametros), un generador de layout HTML/CSS (27,5 M) y un especialista de edicion quirurgica de parches (18,9 M), todos cuantizados a int8 con un peso total de 76,99 MB y un tokenizador Byte-Level BPE compartido de 6.144 tokens. El objetivo es ofrecer generacion de sitios web sin llamadas a API ni LLM en la nube, con descarga unica y cache en IndexedDB.

Es relevante ahora porque demuestra una via alternativa a los transformer para IA en el borde: modelos pequenos, entrenados desde cero, con licencia Apache-2.0 y rendimiento de 22 a 43 tokens por segundo en CPU de un solo hilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residual GRU + SwiGLU FFN, sin self-attention (no Transformer) |
| Parametros totales | 79.805.120 (suma de los tres modelos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente de tamano fijo, sin ventana de atencion) |
| Tipos de cuantizacion | int8 (cuantizacion simetrica por fila con escalas float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propietario MCG2 (cabecera JSON + matrices int8 + escalas float32) |

Desglose por modelo:

| Modelo | Rol | Arquitectura | Parametros | Tamano int8 | Val loss | Val PPL | Velocidad CPU TS |
|---|---|---|---:|---:|---:|---:|---:|
| `copywriter-gen.int8.bin` | Copywriter generativo | 6 capas Residual GRU + SwiGLU (d=640, ff=1280) | 33.454.720 | 32,19 MB | 0,0416 | 1,042 | ~22,7 tok/s |
| `layout-gen.int8.bin` | Generador HTML/CSS | 6 capas Residual GRU + SwiGLU (d=576, ff=1152) | 27.455.040 | 26,44 MB | 0,0572 | 1,059 | ~28,2 tok/s |
| `edit-patch-gen.int8.bin` | Edicion y parches | 5 capas Residual GRU + SwiGLU (d=512, ff=1024) | 18.895.360 | 18,22 MB | 0,0455 | 1,047 | ~42,0 tok/s |
| `tokenizer.json` | Tokenizador compartido | Byte-Level BPE, 6.144 vocab, 5.875 merges | — | 0,14 MB | — | — | — |

## Arquitectura y entrenamiento

Los tres modelos son redes recurrentes de tipo Residual GRU con bloque FFN SwiGLU, sin capas de atencion. Al no existir self-attention, el coste por token es O(1) y el estado recurrente tiene tamano fijo, lo que elimina la necesidad de una ventana de contexto clasica y permite ejecutar la inferencia en JavaScript puro sin kernels de atencion. El formato de pesos MCG2 esta disenado para carga sin copia en el navegador: magic ASCII `"MCG2"`, longitud de cabecera uint32 little-endian, cabecera JSON UTF-8 con descripcion de arquitectura y offsets alineados a 4 bytes, y a continuacion matrices int8 simetricas por fila con escalas float32 y vectores RMSNorm/bias en float32.

El entrenamiento se realizo desde cero ("trained from scratch") segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Tampoco se detalla el procedimiento de cuantizacion int8 mas alla de la simetria por fila. La model card menciona que, al carecer de cross-attention sobre el prompt, los modelos rinden mejor en generacion JSON estructurada, copy y navegacion de nicho, arquitecturas de layout diferenciadas y ediciones quirurgicas de paleta y secciones; para nombres propios fuera de distribucion o cadenas citadas literalmente recomienda una pasada ligera de entity-grounding o copy-pointer en tiempo de ejecucion.

## Capacidades

- Generacion de texto de copy publicitario y de nicho mediante el modelo `copywriter-gen`.
- Generacion de HTML y CSS de layout y componentes mediante `layout-gen`.
- Edicion quirurgica de estado y parches sobre JSON de estado mediante `edit-patch-gen`.
- Generacion de JSON estructurado valido, segun la model card.
- Ejecucion 100% offline en navegador con cache en IndexedDB y sin llamadas a API.
- Inferencia en CPU de un solo hilo en TypeScript/JavaScript puro, sin WASM ni GPU.
- Formatos de prompt especificos por tarea con etiquetas especiales: `<|bos|>`, `<|task:copy|>`, `<|task:layout|>`, `<|task:edit|>`, `<|brief|>`, `<|niche|>`, `<|tone|>`, `<|style|>`, `<|state|>`, `<|edit|>`, `<|out|>`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de paginas web en el navegador sin conexion: el paquete se descarga una vez (76,99 MB), se cachea en IndexedDB y produce copy, layout y ediciones en CPU local a 22-43 tok/s, adecuado para entornos sin red o con requisitos de privacidad.
- Prototipado rapido de landing pages: `copywriter-gen` genera textos por nicho y tono y `layout-gen` produce el HTML/CSS asociado a partir de un brief y un estilo, sin coste de API ni latencia de red.
- Edicion incremental de sitios existentes: `edit-patch-gen` recibe un JSON de estado y una peticion de edicion y devuelve un parche quirurgico, util para cambiar paletas o secciones sin regenerar la pagina completa.
- Aplicaciones educativas y demos de IA en el borde: el paquete sirve para ensenar arquitecturas recurrentes no transformer y despliegue de modelos en navegador con pesos int8 de menos de 80 MB.
- Herramientas de escritorio o extensiones de navegador con requisito de funcionamiento offline: al no depender de servicios en la nube, encaja en flujos donde no se permite enviar datos a terceros.
- Generacion de componentes HTML/CSS en pipelines de contenido: `layout-gen` puede producir plantillas de componentes a partir de descripciones de estilo, integrables en un SDK TypeScript como el enlazado por el autor.
- Edicion asistida de JSON de estado en editores visuales: `edit-patch-gen`, con 18,9 M de parametros y ~42 tok/s, es el mas rapido de los tres y esta pensado para solicitudes de cambio acotadas.

## Benchmarks y rendimiento

La model card solo publica metricas de validacion internas (val loss y val PPL) y velocidad de inferencia en CPU con TypeScript puro. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Modelo | Val loss | Val PPL | Velocidad CPU TS (1 hilo) |
|---|---:|---:|---:|
| `copywriter-gen.int8.bin` | 0,0416 | 1,042 | ~22,7 tok/s |
| `layout-gen.int8.bin` | 0,0572 | 1,059 | ~28,2 tok/s |
| `edit-patch-gen.int8.bin` | 0,0455 | 1,047 | ~42,0 tok/s |

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que la inferencia se ejecuta en CPU. El peso total int8 es de 76,99 MB, por lo que el requisito de memoria es del orden de decenas de MB, no de GB.
- GPU recomendadas: no se requiere GPU; la model card indica ejecucion en CPU de portatil o movil en un solo hilo.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con navegador moderno; no se documentan requisitos minimos de CPU ni de RAM.
- Opciones de despliegue: runtime propio de la libreria `modcluster-mcg2` en TypeScript/JavaScript para navegador; no se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF o safetensors.
- Latencia y throughput: 22-43 tokens por segundo en CPU de un solo hilo segun el modelo, sin WASM ni GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El paquete no es directamente comparable con LLM transformer de proposito general por arquitectura (recurrente sin atencion), tamano (18,9-33,5 M por especialista) y ambito (generacion de sitios web offline). Cualquier comparacion con modelos como TinyLlama, Qwen2.5-0.5B o SmolLM exigiria datos de benchmarks que no se han publicado.

| Modelo | Parametros | Contexto | Licencia | Despliegue | Datos de rendimiento |
|---|---|---|---|---|---|
| ModCluster Website Studio v2 | 79,8 M (total, 3 especialistas) | no disponible (estado recurrente) | Apache-2.0 | Navegador/CPU, runtime propio | val loss/PPL y tok/s |
| Alternativas transformer pequenas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al no usar cross-attention sobre el prompt, el estado recurrente es de tamano fijo; la model card advierte que nombres propios fuera de distribucion o cadenas citadas literalmente requieren una pasada de entity-grounding o copy-pointer en tiempo de ejecucion.
- No se documentan sesgos conocidos, pero al ser modelos entrenados desde cero sin datos de entrenamiento publicados no es posible evaluar su sesgo ni su cobertura linguistica.
- Riesgo de alucinacion en contenido factual no evaluado; el uso previsto es generacion de copy, layout y ediciones, no respuestas factuales.
- Idiomas soportados no disponibles; no hay evidencia de soporte multilingue.
- Formato de pesos propietario MCG2: no hay interoperabilidad documentada con ecosistemas estandar (safetensors, GGUF) ni con servidores de inferencia habituales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- Aunque la licencia es Apache-2.0 y permite uso comercial, no se documentan garantias, evaluaciones de seguridad ni procesos de alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-website-studio-v2
- Sitio web: https://modcluster.com
- SDK: https://github.com/davolu/modcluster-sdk
