# Miwa-Keita/zenz-v3.5-xsmall

## Resumen

zenz-v3.5-xsmall es un modelo de conversión de kana a kanji (かな漢字変換) para japonés, desarrollado por Miwa-Keita. No es un modelo de propósito general: está diseñado específicamente para la tarea de transformar lecturas en hiragana o katakana en la notación correcta con caracteres kanji, que es el núcleo de cualquier motor de entrada (IME) japonés. Con 31.195.520 parámetros y una longitud de contexto de solo 256 tokens, es un modelo deliberadamente compacto orientado a latencia baja en CPU.

La arquitectura combina un decodificador de 8 capas con anchura 256, cuatro flujos residuales (HC4), un mecanismo Engram, Grouped Query Attention con 8 cabezas de consulta y 2 de clave-valor, y capas de mezcla de expertos (MoE) Top-1 con 8 expertos en las capas FFN 4, 6 y 8. Esta combinación busca calidad de conversión con un coste computacional mínimo, algo crítico en un IME que debe responder en milisegundos mientras el usuario escribe.

El modelo se publica bajo licencia CC BY-SA 4.0 y solo soporta japonés. Su relevancia actual radica en que mejora a su predecesor zenz-v3.2-xsmall en el benchmark AJIMEE-Bench (75,0 % frente a 71,0 % de acc@1) manteniendo una velocidad de decodificación notablemente superior en CPU, lo que lo hace adecuado para integrarse en entradas de texto japonesas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con HC4 (4 flujos residuales), Engram, GQA (8 cabezas Q, 2 KV) y MoE Top-1 en capas FFN 4, 6 y 8 |
| Parametros totales | 31.195.520 |
| Parametros activos | Top-1 de 8 expertos por token en las capas MoE (no se especifica el recuento activo exacto) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | BF16 (safetensors); Q8_0 (GGUF, repo separado) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un decodificador autorregresivo de 8 capas y anchura 256. Incorpora cuatro flujos residuales (HC4), un componente denominado Engram y atención con consultas agrupadas (GQA) con 8 cabezas de consulta y 2 de clave-valor. Las capas FFN 4, 6 y 8 sustituyen la FFN densa por una mezcla de expertos con 8 expertos y enrutamiento Top-1, de modo que cada token activa un único experto. La longitud máxima de secuencia es de 256 tokens, coherente con la tarea de conversión de lecturas cortas.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye con implementación propia (requiere `trust_remote_code=True`) y tokenizador no rápido. La innovación principal es la combinación de HC4, Engram y MoE Top-1 en un modelo de 31 millones de parámetros para reducir el coste por token sin sacrificar precisión en la conversión.

## Capacidades

- Conversión de kana a kanji: transforma lecturas en hiragana/katakana a la notación correcta con kanji, con soporte de contexto previo mediante tokens especiales de delimitación.
- Generación de texto restringida a la tarea de conversión; no es un modelo de chat ni de razonamiento general.
- Modo de decodificación greedy verificado en la model card para la evaluación.
- Soporte de contexto: utiliza marcas de inicio y fin de segmento para condicionar la conversión al texto circundante.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüismo: únicamente japonés.

## Casos de uso

- Motor de entrada japonés (IME): el modelo convierte la lectura tecleada por el usuario en la notación con kanji correcta, con latencia de 0,295 ms por token en CPU de 2 hilos, adecuada para respuesta en tiempo real.
- Corrección de homófonos en textos japoneses: dado un contexto previo, el modelo elige la notación kanji correcta entre candidatos homófonos, tarea en la que obtiene 72/100 con contexto en AJIMEE-Bench.
- Normalización de transcripciones: convertir transcripciones fonéticas de voz a texto japonés escrito con kanji en pipelines de subtitulado o actas.
- Preprocesado para motores de búsqueda: normalizar consultas en kana a su forma kanji antes de indexar o buscar.
- Aplicaciones móviles y embebidas: con 31 millones de parámetros y Q8_0 GGUF, cabe en dispositivos de bajos recursos y funciona en CPU sin GPU.
- Procesamiento por lotes de bajo coste: conversión masiva de corpus en kana a kanji en servidores sin acelerador, gracias a su reducido consumo de memoria (repo de 0,1 GB).
- Integración en editores y herramientas de texto: asistencia de conversión en línea dentro de editores japoneses que requieran inferencia local.

## Benchmarks y rendimiento

Resultados en AJIMEE-Bench (JWTD v2/v1, 200 preguntas, Q8_0 GGUF, decodificación greedy, coincidencia exacta del primer candidato):

| Modelo | acc@1 | Con contexto | Sin contexto |
|---|---:|---:|---:|
| zenz-v3.5-xsmall | 75,0 % (150/200) | 72/100 | 78/100 |
| zenz-v3.2-xsmall | 71,0 % (142/200) | 66/100 | 76/100 |

Velocidad de inferencia (Apple M2 Pro, Q8_0 GGUF, KV cache de 64 tokens, ms, p50):

| Modelo | Backend | 1 token | 8 tokens | 16 tokens |
|---|---|---:|---:|---:|
| zenz-v3.5-xsmall | CPU 2 hilos | 0,295 | 1,041 | 1,900 |
| zenz-v3.5-xsmall | Metal | 1,006 | 1,239 | 1,636 |
| zenz-v3.2-xsmall | CPU 2 hilos | 0,660 | 2,366 | 4,438 |
| zenz-v3.2-xsmall | Metal | 0,906 | 1,256 | 1,802 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en BF16 (31 millones de parámetros); menos de 0,1 GB en Q8_0 GGUF.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, aunque la ventaja de latencia en CPU es notable.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), llama.cpp u otros motores compatibles con GGUF Q8_0.
- Latencia: 0,295 ms por token en CPU de 2 hilos (M2 Pro); 1,006 ms por token en Metal. Throughput adecuado para uso interactivo en un IME.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | acc@1 AJIMEE-Bench | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| zenz-v3.5-xsmall | 31,2 M | 256 | 75,0 % | CC BY-SA 4.0 | Hugging Face |
| zenz-v3.2-xsmall | no disponible | no disponible | 71,0 % | no disponible | Hugging Face |
| Otros modelos de conversión kana-kanji | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversión kana-kanji; no es adecuado para generación de texto general, razonamiento ni código.
- Contexto máximo de 256 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta japonés; no hay capacidades multilingües.
- Riesgo de errores en homófonos poco frecuentes o nombres propios; la precisión sin contexto es del 78 % en AJIMEE-Bench.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Requiere `trust_remote_code=True` y tokenizador no rápido, lo que añade dependencia de código del autor.
- No se documentan sesgos específicos ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación o sesgo lingüístico.
- No se han publicado resultados de benchmarks fuera de AJIMEE-Bench en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall
- Versión GGUF Q8_0: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall-gguf
- AJIMEE-Bench: https://github.com/ensan-hcl/AJIMEE-Bench
