# garipovroma/inkling2-mini-run-f

## Resumen

Inkling 2 Mini lenses (run F) es un conjunto de artefactos de interpretabilidad publicados por el usuario garipovroma sobre el modelo base Inkling 2 Mini. No se trata de un modelo generativo independiente, sino de un paquete de "lentes" (mapas de reinicio y traductores FOXTROT) que se aplican sobre las activaciones internas del modelo en posiciones de lectura concretas para estudiar y manipular su representacion latente. El repositorio incluye pesos en safetensors (0,6 GB), readouts con los tokens mas probables por visita y scripts de evaluacion.

Tecnicamente, el run F define mapas de reinicio en las visitas 12 a 47: dada la activacion h en la posicion de lectura, se normaliza x = h/rms(h) y el estado que entra en la visita v se transforma segun rms(h)*(x + (x@X)@Y + z), tras lo cual el resto del modelo continua su ejecucion normal. El run F afina los mapas E-prime en 19 visitas sobre el corpus ECHO mas GOLF, mientras que el resto de visitas conserva el mapa E-prime original.

La relevancia de esta publicacion es acotada pero especifica: sirve a investigadores de interpretabilidad mecanicista que quieran reproducir experimentos de lectura de representaciones, tests de intercambio (swap test) y evaluacion con WorkspaceBench (conjunto GOLF) sobre un modelo concreto. No hay informacion sobre el modelo base en si (parametros, contexto, licencia del modelo subyacente) en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo contiene lentes/mapas sobre un modelo base no descrito) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (los pesos siguen la licencia de la fuente mas restrictiva: CC BY-SA 4.0 de BEAR o CC BY-NC 4.0 de EmpatheticDialogues) |
| Formato de pesos | safetensors (.safetensors) y .pt (readouts) |
| Tamano del repo | 0,6 GB |
| Visitas cubiertas (run F) | 12 a 47 (mapas de reinicio); 26 a 47 (traductores FOXTROT) |
| Claves de los mapas | X{v}, Y{v}, z{v} |

## Arquitectura y entrenamiento

El paquete no define una arquitectura de modelo generativo, sino un mecanismo de intervencion sobre las activaciones de un transformer subyacente (Inkling 2 Mini). Los mapas de reinicio operan sobre la activacion normalizada en la posicion de lectura: x = h/rms(h) y el estado transformado es rms(h)*(x + (x@X)@Y + z), con matrices X e Y y un vector z por visita. Los traductores FOXTROT (visitas 26 a 47) sustituyen el resto del modelo: calculan z = x + (x@U)@V + c y proyectan directamente con lm_head(final_norm(z)), sin ejecutar capas posteriores. Los bundles con compuerta seleccionan un mapa de grupo mediante argmax(x@gW + gb).

El entrenamiento del run F parte de los mapas E-prime (garipovroma/inkling2-mini-restart-echo, bundles/runEp-all.safetensors) y los afina en 19 visitas sobre el corpus ECHO mas GOLF (weights_f.json); el fichero runf/f_bundle.json documenta la procedencia de cada visita. Los datos de entrenamiento son garipovroma/inkling2-mini-dfamilies-echo y garipovroma/inkling2-mini-golf. No se especifican numero de tokens, composicion detallada del dataset ni uso de RLHF/DPO, ya que el objetivo es interpretabilidad, no alineamiento generativo.

## Capacidades

- Lectura de representaciones internas: extraccion de los top-32 tokens y probabilidades por item y visita en los conjuntos practice, golf_eval, golf_test, golf_val y corpus_test.
- Intervencion sobre activaciones: aplicacion de mapas de reinicio en las visitas 12 a 47 para modificar el estado que entra en cada visita.
- Traduccion directa a logits: los traductores FOXTROT permiten proyectar la activacion de una visita intermedia (26 a 47) directamente al vocabulario sin ejecutar las capas restantes.
- Seleccion condicionada por compuerta: los bundles gated eligen mapa de grupo mediante una funcion lineal sobre la activacion.
- Evaluacion de intercambio: incluye SWAP.md para el test de intercambio de representaciones.
- Benchmarking especifico: resultados por conjunto, lente y visita en results/SCORES.md, con el conjunto GOLF como evaluacion held-out de WorkspaceBench.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes para este paquete.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los readouts para analizar que tokens candidatos activa el modelo en cada visita, comparando la evolucion de la representacion a lo largo de las capas.
- Reproduccion de experimentos de lens: aplicar los mapas de reinicio del run F sobre Inkling 2 Mini y verificar los resultados publicados en SCORES.md para cada conjunto y visita.
- Test de intercambio de representaciones: emplear SWAP.md y los bundles para sustituir el estado en una visita por el de otra entrada y medir el efecto en la prediccion.
- Analisis de trayectorias de computacion: los traductores FOXTROT permiten estimar que informacion esta ya presente en la visita 26 frente a la 47, sin ejecutar el resto de capas.
- Evaluacion con WorkspaceBench: utilizar el conjunto GOLF (golf_eval, golf_test, golf_val) como banco de pruebas held-out para medir la fidelidad de las lentes.
- Auditoria de modelos: los mapas de reinicio y las compuertas permiten inspeccionar como se transforma la activacion en posiciones de lectura, util para diagnosticar comportamientos internos antes de desplegar el modelo base.
- Docencia y formacion: el paquete, con pesos de 0,6 GB y readouts en .pt, es lo bastante ligero para ejercicios practicos de interpretabilidad en un entorno con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye results/SCORES.md con puntuaciones por conjunto, lente y visita, y results/REPORT_DATA.md, pero los valores numericos no se han proporcionado en la informacion accesible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; los bundles de lentes ocupan 0,6 GB en disco y los readouts son ficheros .pt de los top-32 tokens, por lo que su carga en memoria es reducida.
- GPU recomendadas: no disponibles. La aplicacion de las lentes requiere ejecutar el modelo base Inkling 2 Mini, cuyos requisitos no se documentan en esta informacion.
- Cabe en GPU de consumo: no disponible, al depender del modelo base subyacente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato safetensors y los .pt sugieren carga directa con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de interpretabilidad con mapas de reinicio o traductores FOXTROT sobre el mismo modelo base, ni especificaciones del modelo subyacente que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El paquete no es un modelo generativo autonomo: requiere el modelo base Inkling 2 Mini, cuyas especificaciones y licencia no se detallan en la informacion disponible.
- Licencia restrictiva: aunque la etiqueta es "other", los pesos heredan la licencia de la fuente mas restrictiva, CC BY-NC 4.0 de EmpatheticDialogues, lo que prohibe el uso comercial de los artefactos derivados de esa fuente.
- Cobertura parcial: los mapas de reinicio solo cubren las visitas 12 a 47 y los traductores FOXTROT las visitas 26 a 47; el resto de visitas conserva los mapas E-prime originales.
- Riesgo de sobreajuste a los conjuntos de evaluacion: los resultados en golf_eval y corpus_test deben interpretarse con cautela, ya que el run F se afino sobre ECHO y GOLF.
- Sin datos de sesgos, alucinacion o multilingueismo: al no ser un modelo de generacion, estas limitaciones dependen del modelo base y no se documentan aqui.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que limita la validacion externa de los resultados.
- No se proporcionan instrucciones de uso, scripts de carga ni dependencias, lo que puede dificultar la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-run-f
- Mapas E-prime de origen: https://huggingface.co/garipovroma/inkling2-mini-restart-echo
- Dataset ECHO: https://huggingface.co/garipovroma/inkling2-mini-dfamilies-echo
- Dataset GOLF: https://huggingface.co/garipovroma/inkling2-mini-golf
