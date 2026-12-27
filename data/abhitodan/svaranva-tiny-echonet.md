# Abhitodan/svaranva-tiny-echonet

## Resumen

SVARANVA TinyEchoNet es un modelo de audio-to-audio desarrollado por Abhitodan que implementa un post-filtro causal de cancelacion de eco no lineal. Se trata de una red GRU de 32 bandas en escala ERB (Glasberg-Moore) disenada para colocarse despues de un AEC (acoustic echo canceller) de Kalman en dominio frecuencial lineal, con el objetivo de suprimir el eco residual no lineal provocado por la saturacion (clipping) de altavoces en portatiles.

El modelo es extremadamente compacto: 20.432 parametros y un fichero ONNX de 81,42 KB en FP32, con inferencia en CPU de un solo hilo en 1,94 ms por bloque de 20 ms. Su relevancia radica en que, segun los datos del autor, mejora el ERLE de 17,52 dB (Kalman lineal) a 40,54 dB (+23,02 dB) en escenarios de clipping fuerte de portatil, lo que lo hace viable para despliegue en edge y tiempo real sobre CPU.

La arquitectura es una GRU causal que predice una mascara de ganancia por banda ERB a partir de features log-magnitud del residuo, el eco predicho y la senal de referencia, manteniendo estado oculto entre bloques para garantizar causalidad. La licencia es Apache-2.0 y no constan datos de idiomas ni de composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU causal de 32 bandas ERB (escala Glasberg-Moore) como post-filtro de AEC |
| Parametros totales | 20.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por bloques de 20 ms con estado oculto `h_in`/`h_out` de dimension 48) |
| Tipos de cuantizacion | FP32 (ONNX); no consta soporte de cuantizacion adicional |
| Idiomas soportados | no disponible (modelo de senal de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`tiny_echonet.onnx`, 81,42 KB) |

## Arquitectura y entrenamiento

El modelo es una red recurrente GRU causal que opera sobre 32 bandas ERB segun la escala Glasberg-Moore. Recibe tres entradas: `feat [1, 1, 96]` (log-magnitud ERB concatenada de la senal residual, el eco predicho y la referencia), `h_in [1, 1, 48]` (estado oculto previo) y devuelve `gain [1, 1, 32]` (mascara de ganancia ERB en el rango [0, 1]) y `h_out [1, 1, 48]` (nuevo estado oculto). La causalidad se garantiza por la ausencia de miradas hacia el futuro dentro del bloque de 20 ms y por la propagacion del estado oculto entre bloques.

El modelo no se centro en texto ni en datos linguisticos, sino en senales de voz de altavoces de portatil con clipping no lineal. No se dispone de informacion sobre el numero de tokens o de horas de audio de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este tipo de modelo). La innovacion tecnica principal es el uso de una GRU compacta sobre bandas ERB para corregir la no linealidad del eco, en lugar de modelos neuronales grandes, lo que permite inferencia de 1,94 ms por bloque de 20 ms en CPU de un solo hilo.

## Capacidades

- Cancelacion de eco no lineal (AEC post-filtrado) tras un AEC lineal de Kalman en dominio frecuencial.
- Supresion de eco residual provocado por la saturacion (clipping) de altavoces en portatiles.
- Procesamiento causal por bloques de 20 ms con estado recurrente entre bloques.
- Generacion de mascara de ganancia por banda ERB (32 bandas) en el rango [0, 1].
- Inferencia en tiempo real sobre CPU de un solo hilo (1,94 ms por bloque de 20 ms).
- Ejecucion mediante ONNX Runtime en entornos edge.
- No incluye capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso para texto.

## Casos de uso

- Videollamadas en portatiles sin auriculares: el modelo se sitúa después del AEC lineal del cliente VoIP para suprimir el eco residual causado por el clipping del altavoz, mejorando el ERLE de 17,52 dB a 40,54 dB en condiciones de clipping fuerte.
- Telefonía VoIP en tiempo real: con bloques de 20 ms y 1,94 ms de cómputo en CPU, encaja dentro del presupuesto de frame sin invocar GPU ni recursos especializados.
- Reuniones conferenciadas en salas equipadas con altavoces integrados: funciona como etapa final tras un AEC lineal para eliminar reverberación no lineal y artefactos cuando se satura el altavoz.
- Llamadas por voz en navegador (WebRTC): el fichero ONNX de 81,42 KB se puede desplegar en el cliente o en el servidor intermedio sin penalización de ancho de banda ni GPU.
- Dispositivos edge con CPU limitada, como routers de voz o pequeños sistemas embebidos, donde el modelo cabe en memoria y no requiere aceleradores dedicados.
- Integración en pipelines de procesado de audio en la nube para escenarios de bajo coste, al ser ejecutable en ONNX Runtime sobre CPU estándar.
- Pruebas A/B de calidad de cancelación de eco en sistemas de audio con portátiles de gama baja, comparando la salida con y sin el post-filtro.

## Benchmarks y rendimiento

Los únicos datos de benchmark facilitados en la información disponible provienen del autor:

| Escenario | Métrica | Resultado |
|---|---|---|
| Portátil con clipping no lineal fuerte | ERLE lineal (Kalman) | 17,52 dB |
| Portátil con clipping no lineal fuerte | ERLE con TinyEchoNet | 40,54 dB |
| Portátil con clipping no lineal fuerte | Mejora de ERLE | +23,02 dB |
| Inferencia (1 hilo CPU) | Latencia por bloque de 20 ms | 1,94 ms |

No se han publicado resultados de benchmarks adicionales (por ejemplo, PESQ, STOI o MOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo pesa 81,42 KB en FP32 ONNX y se ejecuta sobre CPU.
- GPU recomendadas: ninguna necesaria; puede ejecutarse en CPU de un solo hilo en 1,94 ms por bloque de 20 ms.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): posible mediante ONNX Runtime, aunque el uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (librería declarada en la model card), con integración directa en aplicaciones de audio que consuman el grafo ONNX.
- Latencia y throughput estimados: 1,94 ms por bloque de 20 ms en 1 hilo de CPU, según los datos del autor.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos de post-filtrado de eco no lineal en la información proporcionada, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se han publicado evaluaciones por tipo de altavoz, dispositivo, genero de voz o idioma.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; sin embargo, la máscara de ganancia por banda puede atenuar indebidamente componentes de voz solapadas con el eco en caso de error de clasificacion.
- Limitaciones de contexto o idioma: modelo independiente del idioma; los datos de idiomas no están disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, manteniendo la atribucion y las notas de licencia.
- Caveats para produccion: solo hay un punto de benchmark publicado (portátil con clipping fuerte); no se conocen resultados en otros escenarios (auriculares, salas reverberantes, eco casi lineal), y la causalidad con bloques de 20 ms puede limitar el rendimiento en condiciones cambiantes.
- El modelo está pensado como post-filtro tras un AEC lineal de Kalman; sin esa etapa previa su eficacia no está documentada.
- El repositorio indica tamaño 0,0 GB y 0 descargas en la informacion de Hugging Face, aunque la model card reporta un fichero de 81,42 KB; conviene verificar el contenido real del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Abhitodan/svaranva-tiny-echonet
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) para este modelo.
