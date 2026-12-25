# dtt-jp/zenzlite-v3-sweetzenz-small-iq4xs

## Resumen
zenzlite-v3-sweetzenz-small-iq4xs es un modelo de reranking para conversion kana-kanji (entrada de texto japonesa, IME) publicado por dtt-jp. Deriva del modelo Sweet Zenz v1.2 small de haruuuuu-1256 y empaqueta sus pesos en formato propietario `SWZENZ02` para su uso integrado en SweetIME Lite, un teclado japonés para terminales Android 8.1 ARMv7 con poca memoria, como el AQUOS Keitai 3.

El modelo emplea una arquitectura GPT-2 (12 capas, 768 dimensiones, 12 cabezas, vocabulario de 6000 tokens, pesos `wte` compartidos) y se distribuye como un unico archivo cuantizado en IQ4_XS con posiciones de contexto reducidas a 384 y token EOS 3. No genera texto libre: actua como reranker de candidatos de conversion, puntuando alternativas que un diccionario externo produce.

Su interes practico radica en ofrecer un perfil "de alta precision" opcional que se descarga desde la aplicacion, manteniendo un consumo de memoria contenido en el host (92.1 MiB de RSS pico medido en x86_64). No obstante, la mayoria de mediciones son de escritorio: las pruebas en dispositivo real siguen pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer autoregresivo), `n_layer=12`, `n_embd=768`, `n_head=12`, `vocab=6000`, `wte` compartido |
| Parametros totales | 50 tensores (tamano de archivo cuantizado: 49,399,232 bytes); parametros exactos no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 (`n_positions=384`) |
| Tipos de cuantizacion | IQ4_XS (los 50 tensores) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `SWZENZ02` (archivo `v3_sweetzenz-iq4wte-p384.swz`, 49,399,232 B, SHA-256 `adf5f65358f61770080f8c2d3d2b20847cd9379f8d92a4e65b7851cf8fe29a08`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es GPT-2 convencional con 12 capas transformer, dimension de embedding 768, 12 cabezas de atencion y vocabulario de 6000 tokens, con pesos de embedding de entrada y salida compartidos (`wte` atado). El contexto efectivo se limita a 384 posiciones, suficiente para el reranking de candidatos en conversion kana-kanji. El modelo se usa como reranker de un IME: dado un diccionario de candidatos, puntua y ordena las propuestas.

Este repositorio no entrena el modelo desde cero: toma los pesos bf16 de `haruuuuu-1256/sweet-zenz-v1.2-small` (commit `ab458adfb31c22a82eb772159ab998ebc342dd11`, licencia CC BY-SA 4.0) y los cuantiza integramente a IQ4_XS, empaquetandolos en el formato `SWZENZ02`. El resultado se carga con el loader `Zenz::load` de SweetIME Lite. No se documentan en la informacion disponible los datos de preentrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades
- Reranking de candidatos de conversion kana-kanji (Japones) para IME.
- Puntuacion de hipotesis en el formato `SWZENZ02` mediante el loader de SweetIME Lite.
- Ejecucion en dispositivos con recursos limitados: cuantizacion IQ4_XS para reducir huella de memoria.
- Integracion con diccionarios externos del proyecto `DTT-JP/sweet-ime-lite-assets` (`sw02_d7000_k1024r.dict`, `sw02_d5500_k1024r.dict`).
- Perfil opcional de "alta precision" descargado desde la propia aplicacion IME.
- No soporta generacion libre de texto arbitrario; es un componente de puntuacion dentro del pipeline del IME.
- Soporte de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponibles.

## Casos de uso
- Conversion de texto japones en teclados moviles modestos: el modelo puntua los candidatos generados por el diccionario y reordena la lista para presentar primero el mas probable; su contexto de 384 tokens es suficiente para la conversion por frase corta.
- Equipos Android 8.1 ARMv7 con memoria limitada: con cuantizacion IQ4_XS y un archivo de 49 MB, encaja en el perfil de memoria de terminales como el AQUOS Keitai 3, si el dispositivo tiene margen suficiente para el RSS pico medido (92.1 MiB en host).
- Correccion de errores de conversion en IME ya existentes: al integrarse via `Zenz::load` en SweetIME Lite, corrige candidatos erroneos de diccionario sin cambiar el flujo de entrada del usuario.
- Comparativa offline de diccionarios: con `sw02_d7000_k1024r.dict` alcanza 81.5% Acc@1 en AJIMEE-Bench, lo que permite evaluar empaquetados de diccionario mas pequenos (`sw02_d5500_k1024r.dict`, 78.5% Acc@1).
- Evaluacion de calidad de IME en corpus controlados: el benchmark AJIMEE-Bench (200 items, JWTD_v2/v1) permite medir Acc@1, MinCER, MRR@10 y latencias en un pipeline reproducible con `sweet-cli eval-ajimee`.
- Prototipos de teclados japoneses para hardware antiguo: sirve como referencia de "perfil alta precision" frente a los modelos pequenos incluidos de serie en el APK (aproximadamente 47 MiB de RSS).

## Benchmarks y rendimiento
Mediciones realizadas en AJIMEE-Bench (200 items, `JWTD_v2/v1`) sobre host x86_64 (AMD EPYC 9R14, 4 vCPU / 4 GB RAM):

| Diccionario | Tamano | Acc@1 | mean MinCER | Top-5 | Top-10 | MRR@10 | mean ms | p50 ms | p95 ms | VmHWM |
|---|---|---|---|---|---|---|---|---|---|---|
| `sw02_d7000_k1024r.dict` | 14.18 MB | 81.5% (163/200) | 1.811% | 87.0% | 89.0% | 0.8365 | 39.20 | 27.20 | 111.37 | 92.1 MiB |
| `sw02_d5500_k1024r.dict` | 4.84 MB | 78.5% (157/200) | 3.024% | 83.0% | 84.0% | 0.8010 | 43.08 | 29.49 | 124.42 | 82.3 MiB |

Referencias del autor:
- Modelo bf16 original `sweet-zenz-v1.2-small` sin cuantizar y diccionario completo SWDICT01 (`system.dict`): 88.0% (176/200), MinCER 1.32%. La cuantizacion IQ4_XS supone una caida de aproximadamente 6.5 puntos porcentuales de Acc@1.
- Modelos pequenos de la familia `Miwa-Keita/zenz-v3.1-xsmall` (12.39 MB): 71.0-72.5% con el mismo diccionario, segun el autor.
- Verificacion oficial con `sweet-cli eval-ajimee`: 163/200 (81.50%), coincide con la medicion reportada.

## Requisitos de hardware
- Huella en host x86_64: VmHWM (RSS pico) de 92.1 MiB con diccionario grande y 82.3 MiB con el pequeno; el modelo empaquetado ocupa 49,399,232 bytes en disco.
- GPU recomendada: no aplica; el modelo esta pensado para CPU en terminales modestos. No se documenta despliegue en GPU.
- Encaje en GPU consumer: no aplica; no hay informacion sobre uso en A100, H100 ni RTX 4090.
- Dispositivo objetivo: IME en Android 8.1 / armv7a, con ejemplo de referencia AQUOS Keitai 3 (Snapdragon 210, 1 GB RAM). Segun el autor, el VmHWM de 92.1 MiB supera el de los modelos incluidos por defecto (aproximadamente 47 MiB), por lo que puede ser demasiado pesado en terminales con poca memoria libre.
- Opciones de despliegue: carga via `Zenz::load` de SweetIME Lite; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput en dispositivo real: no disponibles (las mediciones de latencia son solo en host x86_64: mean 39.20 ms, p50 27.20 ms, p95 111.37 ms con el diccionario grande).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Acc@1 (AJIMEE-Bench) | Licencia |Notas |
|---|---|---|---|---|---|
| zenzlite-v3-sweetzenz-small-iq4xs (este) | archivo 49.4 MB, IQ4_XS | 384 | 81.5% (diccionario `sw02_d7000`) | CC BY-SA 4.0 | Perfil alta precision opcional en SweetIME Lite |
| `haruuuuu-1256/sweet-zenz-v1.2-small` (bf16) | bf16, sin cuantizar | no disponible | 88.0% con diccionario completo | CC BY-SA 4.0 | Referencia sin cuantizar; mayor precision y mayor huella |
| `Miwa-Keita/zenz-v3.1-xsmall` (modelos pequenos) | 12.39 MB | no disponible | 71.0-72.5% | no disponible | Alternativa ligera del mismo ecosistema |

## Limitaciones y advertencias
- Caida de precision por cuantizacion: aproximadamente 6.5 puntos de Acc@1 frente al bf16 original (88.0% frente a 81.5% con el diccionario grande).
- Sin mediciones en dispositivo real: velocidad, memoria pico y calidad percibida en el AQUOS Keitai 3 estan pendientes; los numeros publicados son de host x86_64.
- Consumo elevado frente a alternativas incluidas: el RSS pico en host (92.1 MiB) casi duplica el de los modelos por defecto de SweetIME Lite (aproximadamente 47 MiB), lo que puede hacerlo inviable en terminales con poca RAM.
- Idioma unico: solo japones; no tiene capacidades multilingues.
- Contexto muy corto (384 posiciones): no adecuado para tareas de generacion o razonamiento sobre secuencias largas.
- No es un modelo de proposito general: su uso esta restringido al reranking de candidatos para IME; no soporta tool calling, agentes, vision ni audio.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir derivados bajo la misma licencia, lo que limita su uso en productos cerrados.
- Riesgo de sesgo y alucinacion: no se han documentado evaluaciones especificas; al ser un reranker, los errores se manifiestan como candidatos mal ordenados en la conversion.
- Formato propietario `SWZENZ02`: solo se carga con el loader de SweetIME Lite; no es directamente compatible con llama.cpp, vLLM ni otros runtimes estandar.

## Enlaces
- Hugging Face: https://huggingface.co/dtt-jp/zenzlite-v3-sweetzenz-small-iq4xs
- Modelo base: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Repositorio SweetIME Lite: https://github.com/DTT-JP/sweet-ime-lite
- Diccionarios y recursos: https://huggingface.co/DTT-JP/sweet-ime-lite-assets
- Descarga directa del archivo: https://huggingface.co/DTT-JP/zenzlite-v3-sweetzenz-small-iq4xs/resolve/main/v3_sweetzenz-iq4wte-p384.swz
- Coleccion SweetIME Lite en Hugging Face: no disponible (enlace exacto no proporcionado)
- Paper tecnico: no disponible
