# mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Gates

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado, sino un paquete de configuracion experimental de puertas de enrutamiento (gates) para el runtime Basalt-Ada aplicado sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario `mixture88` bajo licencia MIT y contiene unicamente tablas JSON con umbrales de corte por experto, un script auxiliar de instalacion (`apply_gate.py`) y listas de checksums. No incluye pesos, vectores medios ni binarios compilados.

El paquete define dos perfiles alternativos de corte de expertos, denominados Edge y Sprint, que funcionan en modo `mean85-rank2` del runtime fijado. Edge busca el mismo presupuesto de error ajustado por sensibilidad que el perfil de referencia mean85, mientras que Sprint permite hasta un 15 % mas de error ajustado a cambio de reducir lecturas de pesos en frio. La relevancia es acotada: se trata de una optimizacion de inferencia para un runtime concreto con configuracion de dos GPU, no de un modelo desplegable de forma autonoma.

Cada tabla contiene 40 filas de 384 umbrales (15.360 valores FP32 en total), con cortes limitados a 0,31. El autor no publica estimaciones de mejora de velocidad, correccion ni tiempo de finalizacion de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no define arquitectura; depende del modelo base DeepSeek-V4.1-Flash-1214 y del runtime Basalt-Ada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no contiene pesos; tablas JSON (`data/edge.json`, `data/sprint.json`) con array `thresholds` de 40x384 valores FP32 |

## Arquitectura y entrenamiento

El artefacto es un complemento de inferencia, no un modelo entrenado con un corpus propio. Se apoya en el runtime Basalt-Ada en modo `mean85-rank2` y en los vectores medios calibrados del runtime original, junto con las recetas AdaMix 2.5 o AdaMix 2.23 del mismo autor. Las puertas se aplican durante la decodificacion: el runtime protege los dos pesos de router mas altos por token y, para un experto ausente, solo permite sustituir su salida por su vector medio ponderado si todas sus apariciones en la ventana de verificacion quedan fuera de esas dos posiciones y por debajo de su umbral. Un umbral cero mantiene siempre al experto. Los expertos residentes y la fase de prefill usan el calculo original.

Las estimaciones de entrenamiento se calculan sobre los datos usados para elegir las puertas, comparando cada candidata con mean85 rank 2 sobre el mismo paquete. Asumen residencia inicial fija en GPU y anchuras de verificacion equiprobables entre uno y seis, contando una lectura completa de experto por cada experto ausente distinto que deba ejecutarse en la ventana. El error bruto suma diferencias al cuadrado entre salidas de experto y sus medias, ponderadas por pesos de router al cuadrado y normalizadas por la energia de salida enrutada; el error ajustado pondera ademas cada capa por su efecto estimado en la distribucion de salida del modelo. Estas cifras omiten interacciones entre sustituciones simultaneas y no acotan el efecto sobre las respuestas generadas.

## Capacidades

- Paquete de configuracion de puertas de corte de expertos para el runtime Basalt-Ada en modo `mean85-rank2`.
- Dos perfiles seleccionables: Edge (mismo presupuesto de error ajustado que mean85) y Sprint (hasta un 15 % mas de error ajustado para reducir lecturas de pesos en frio).
- Script auxiliar `apply_gate.py` que instala una tabla en un arbol de fuentes limpio antes de la compilacion.
- Verificacion de integridad mediante `SHA256SUMS`, `manifest.json` y checksums de cortes compilados.
- Compatibilidad con las recetas AdaMix 2.5 y AdaMix 2.23 del mismo autor.
- No incluye capacidades de generacion de texto, codigo, vision, tool calling ni agentes por si mismo; estas dependen del modelo base y del runtime.
- No contiene pesos, vectores medios ni binarios compilados.

## Casos de uso

- Optimizacion de memoria en inferencia con dos GPU: aplicar Edge o Sprint sobre el runtime Basalt-Ada permite reducir el numero estimado de lecturas de pesos en frio (4,06 % y 8,26 % respectivamente en el paquete 2.5) manteniendo el esquema de residencia inicial fija.
- Evaluacion experimental de politicas de corte de expertos: investigadores que comparan presupuestos de error ajustado por sensibilidad pueden usar Edge como referencia casi neutra y Sprint como alternativa agresiva.
- Reproducibilidad de builds: el flujo con `apply_gate.py check` y `apply_gate.py apply` junto con los checksums publicados permite verificar que la tabla instalada coincide con la revision esperada.
- Integracion en pipelines de compilacion personalizados: el helper modifica unicamente `tail_profile.inc` en el directorio de trabajo, lo que facilita generar variantes de runtime sin tocar el repositorio original.
- Auditoria de configuracion en produccion: la comparacion del SHA-256 del corte compilado con la tabla publicada sirve para confirmar que el binario desplegado usa la puerta declarada.
- Experimentacion con decodificacion especulativa: el esquema de proteccion de los dos pesos de router mas altos y la ventana de verificacion de uno a seis tokens encaja con flujos de verificacion especulativa, aunque el autor no publica mediciones de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo ofrece estimaciones sobre los datos de entrenamiento usados para elegir las puertas:

| Paquete | Puerta | Lecturas de pesos en frio estimadas ahorradas | Cambio de error bruto | Cambio de error ajustado |
|---|---|---:|---:|---:|
| 2.5 | Edge | 4,06 % | +3,139 % | -0,005 % |
| 2.5 | Sprint | 8,26 % | +18,347 % | +14,606 % |
| 2.23 | Edge | 3,97 % | +3,002 % | -0,023 % |
| 2.23 | Sprint | 8,26 % | +18,303 % | +14,633 % |

El autor advierte explicitamente de que estas estimaciones no establecen ninguna mejora en velocidad, correccion ni tiempo de finalizacion de tareas.

## Requisitos de hardware

- Configuracion de dos GPU segun los requisitos del runtime Basalt-Ada fijado; no se detallan modelos concretos de GPU.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compilacion del runtime Basalt-Ada con CMake tras ejecutar `prepare.py prepare mean85` y `apply_gate.py apply`, seguida de `prepare.py config mean85-rank2`; requiere variables de entorno como `BASALT_TAIL_MEANS`.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. El artefacto es un paquete de configuracion de puertas para un runtime concreto, no un modelo de lenguaje, por lo que no existen alternativas comparables en la misma categoria de modelo. Como referencias dentro del mismo ecosistema del autor se pueden citar el runtime original `DeepSeek-V4.1-Flash-1214-Basalt-Ada-Runtime` y las recetas `AdaMix 2.5` y `AdaMix 2.23`, pero no son modelos comparables en parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El paquete no contiene pesos, vectores medios ni binarios compilados; no es desplegable de forma autonoma.
- Las estimaciones de ahorro y error se calculan sobre los datos de entrenamiento usados para elegir las puertas, no sobre cargas reales de produccion.
- Las estimaciones omiten interacciones entre sustituciones simultaneas; Edge puede aumentar el error bruto aunque el error ajustado apenas cambie.
- Ninguna de las dos metricas acota el efecto sobre las respuestas generadas; el contenido real de cache, las transferencias, la especulacion y los cambios en la longitud de salida pueden alterar los resultados.
- El autor declara explicitamente que no se establece mejora alguna en velocidad, correccion ni tiempo de finalizacion.
- Sprint acepta hasta un 15 % mas de error ajustado, con un aumento de error bruto de aproximadamente 18 %, lo que lo hace inadecuado para escenarios sensibles a la fidelidad.
- La instalacion requiere snapshots locales completos y de confianza, verificacion de checksums y revision manual de ambos repositorios.
- El helper se niega a modificar un build existente o a cambiar de puerta in situ; hay que elegir una sola puerta por compilacion.
- Un flag de omision mal usado puede eliminar contribuciones por completo; hay que conservar las asignaciones de entorno, incluida `BASALT_TAIL_MEANS`.
- La configuracion por si sola no identifica la puerta compilada; es necesario comparar el SHA-256 del corte compilado con la tabla publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la libreria declarada es `basalt`, poco extendida.
- No se declaran idiomas soportados ni datos de sesgo o alucinacion propios del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Gates
- Runtime Basalt-Ada fijado: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Runtime/tree/65ba5c06ccca7c544d35b2a2497e0c5bbd533401
- Instrucciones del runtime: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Runtime/blob/65ba5c06ccca7c544d35b2a2497e0c5bbd533401/README.md
- Receta AdaMix 2.5: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt
- Receta AdaMix 2.23: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-2.23-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
